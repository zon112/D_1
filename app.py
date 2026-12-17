import streamlit as st
import pandas as pd

st.set_page_config(page_title='HDB Rent Explorer', page_icon='🏠', layout='wide')


@st.cache_data
def load(path):
    return pd.read_csv(path)


key = load('outputs/key_numbers.csv')
national = load('outputs/national_monthly.csv')
growth = load('outputs/growth_town_flat.csv')
features = load('outputs/town_features.csv')
value = load('outputs/value_table.csv')
coords = load('data/clean/town_coords.csv')

latest_window = key[key['metric'] == 'latest_window']['value'].iloc[0]
rent_now = float(key[key['metric'] == 'median_rent_latest']['value'].iloc[0])
change = float(key[key['metric'] == 'pct_change_2021_latest']['value'].iloc[0])
n_rentals = int(float(key[key['metric'] == 'n_rentals_total']['value'].iloc[0]))
grad_salary = int(float(key[key['metric'] == 'grad_salary']['value'].iloc[0]))

st.sidebar.title('🏠 HDB Rent Explorer')
st.sidebar.write('Where are HDB rents rising fastest, why, and where can a young renter get the best value?')
st.sidebar.write('Data: HDB, MOE and OneMap via data.gov.sg')
st.sidebar.write('Latest 12 months: ' + latest_window)
st.sidebar.caption('BuildingBloCS Datathon 2026 · Team CYYJ, PZM, CGT, KZP')

tab1, tab2, tab3, tab4 = st.tabs(['📈 Overview', '🚀 Fastest risers', '🔍 What drives it?', '💡 Best-value finder'])

with tab1:
    st.header('Rents surged, then levelled off')
    col1, col2, col3 = st.columns(3)
    col1.metric('Median rent now', 'S$' + format(int(rent_now), ','))
    col2.metric('Change since 2021', '+' + str(change) + '%')
    col3.metric('Rentals analysed', format(n_rentals, ','))
    st.line_chart(national, x='month', y='monthly_rent', y_label='Median monthly rent (S$)')
    st.caption('Source: HDB Renting Out of Flats (data.gov.sg). Rents are declared by owners and not checked by HDB.')

with tab2:
    st.header('Which towns rose fastest?')
    flat = st.selectbox('Flat type', ['3-ROOM', '4-ROOM', '5-ROOM', 'EXECUTIVE'], index=1)
    top_n = st.slider('Show top N towns', 5, 20, 10)
    chosen = growth[growth['flat_type'] == flat]
    chosen = chosen.sort_values('pct_change', ascending=False)
    chosen = chosen.head(top_n)
    st.bar_chart(chosen, x='town', y='pct_change', y_label='Rent rise since 2021 (%)', sort='-pct_change')
    table = chosen[['town', 'rent_start', 'rent_latest', 'pct_change', 'n_start', 'n_latest']]
    table = table.rename(columns={'town': 'Town', 'rent_start': '2021 median (S$)', 'rent_latest': 'Latest median (S$)',
                                  'pct_change': 'Rise (%)', 'n_start': 'Rentals 2021', 'n_latest': 'Rentals latest'})
    st.dataframe(table, hide_index=True)
    st.caption('Only towns with 30+ rentals in both periods are shown.')

with tab3:
    st.header('What is linked to faster rent growth? (4-room flats)')
    factors = {'Distance to CBD (km)': 'dist_cbd_km', '2021 rent (S$)': 'rent_start',
               'Median flat age (years)': 'median_flat_age', 'New-supply share (%)': 'new_supply_share'}
    label = st.selectbox('Compare rent growth with', list(factors.keys()))
    column = factors[label]
    st.scatter_chart(features, x=column, y='pct_change', x_label=label, y_label='4-room rent rise since 2021 (%)')
    r = features['pct_change'].corr(features[column])
    if abs(r) < 0.3:
        strength = 'weak'
    elif abs(r) <= 0.6:
        strength = 'moderate'
    else:
        strength = 'strong'
    st.metric('Correlation (r)', str(round(r, 2)) + ' (' + strength + ')')
    st.info('Correlation shows that two things move together. It does not prove that one causes the other.')
    with st.expander('What is r?'):
        st.write('A number from -1 to +1. Near +1: both go up together. Near -1: one goes up as the other goes down. Near 0: no clear link.')

with tab4:
    st.header('Best-value finder')
    st.write('Tell us about you, and we will rank towns by value for money.')
    col1, col2 = st.columns(2)
    salary = col1.number_input('Your gross monthly salary (S$)', 1000, 20000, grad_salary, step=100)
    flat = col1.selectbox('Flat you would share with friends', ['3-ROOM', '4-ROOM', '5-ROOM'], index=1)
    budget = col2.slider('Max rent per person (S$/month)', 500, 2500, 1300, step=50)
    care = col2.slider('How much do you care about being close to the city centre? (%)', 0, 100, 30)

    options = value[value['flat_type'] == flat]
    options = options[options['rent_per_person'] <= budget]

    if len(options) == 0:
        st.info('No towns fit this budget. Try raising it.')
    else:
        options = options.copy()
        if len(options) == 1:
            options['score'] = 0
        else:
            price_score = (options['rent_per_person'] - options['rent_per_person'].min()) / (options['rent_per_person'].max() - options['rent_per_person'].min())
            distance_score = (options['dist_cbd_km'] - options['dist_cbd_km'].min()) / (options['dist_cbd_km'].max() - options['dist_cbd_km'].min())
            weight = care / 100
            options['score'] = (1 - weight) * price_score + weight * distance_score
        options['pct_of_salary'] = (options['rent_per_person'] / salary * 100).round(1)
        options = options.sort_values('score')

        best = options.iloc[0]
        st.success('Top pick: ' + best['town'] + ' — S$' + str(int(best['rent_per_person'])) + ' per person ('
                   + str(best['pct_of_salary']) + '% of your salary), ' + str(best['dist_cbd_km']) + ' km from the CBD')
        if best['pct_of_salary'] > 30:
            st.warning('This is above the common guideline of spending at most 30% of income on rent.')

        top10 = options.head(10)
        table = top10[['town', 'rent_per_person', 'pct_of_salary', 'dist_cbd_km']]
        table = table.rename(columns={'town': 'Town', 'rent_per_person': 'Rent per person (S$)',
                                      'pct_of_salary': '% of your salary', 'dist_cbd_km': 'km to CBD'})
        st.dataframe(table, hide_index=True)

        top5 = pd.merge(options.head(5), coords[['town', 'lat', 'lon']], on='town')
        st.map(top5, latitude='lat', longitude='lon')

    with st.expander('How is this calculated?'):
        st.write('Rent per person = the town\'s median rent for that flat type in the last 12 months, divided by the number of '
                 'bedrooms (3-room = 2, 4-room and 5-room = 3), assuming friends share a whole flat. '
                 'We score each town\'s rent per person and distance from 0 (best) to 1 (worst), then blend the two '
                 'using how much you care about distance. The lowest blended score is the best value for you.')
