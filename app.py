import streamlit as st
import pandas as pd

st.set_page_config(page_title='HDB Rent Explorer', page_icon='🏠', layout='wide')


@st.cache_data
def load_data():
    rentals = pd.read_csv('data/rentals.csv')
    rentals['month'] = pd.to_datetime(rentals['rent_approval_date'])
    rentals['year'] = rentals['month'].dt.year
    coords = pd.read_csv('data/town_coords.csv')
    return rentals, coords


rentals, coords = load_data()
grad_salary = 4400  # median fresh grad pay, MOE survey 2024 (worked out in analysis.ipynb)

# compare 2021 with the latest 12 months
last_month = rentals['month'].max()
latest = rentals[rentals['month'] >= last_month - pd.DateOffset(months=11)]
start = rentals[rentals['year'] == 2021]

# median rent and number of rentals for each town + flat type
before = start.groupby(['town', 'flat_type'])['monthly_rent'].median().reset_index()
before['n_start'] = start.groupby(['town', 'flat_type'])['monthly_rent'].count().values
after = latest.groupby(['town', 'flat_type'])['monthly_rent'].median().reset_index()
after['n_latest'] = latest.groupby(['town', 'flat_type'])['monthly_rent'].count().values
growth = pd.merge(before, after, on=['town', 'flat_type'], suffixes=('_2021', '_now'))
growth = growth[(growth['n_start'] >= 30) & (growth['n_latest'] >= 30)]
growth['pct_change'] = ((growth['monthly_rent_now'] - growth['monthly_rent_2021']) / growth['monthly_rent_2021'] * 100).round(1)

# 4-room towns with distance to the CBD
towns = growth[growth['flat_type'] == '4-ROOM']
towns = pd.merge(towns, coords, on='town')

# rent per person if friends share a whole flat
value = after[after['n_latest'] >= 30]
value = value[value['flat_type'].isin(['3-ROOM', '4-ROOM', '5-ROOM'])]
value['bedrooms'] = 3
value.loc[value['flat_type'] == '3-ROOM', 'bedrooms'] = 2
value['rent_per_person'] = (value['monthly_rent'] / value['bedrooms']).round(0)
value = pd.merge(value, coords, on='town')

# Sidebar
st.sidebar.title('🏠 HDB Rent Explorer')
st.sidebar.write('Where are HDB rents rising fastest, why, and where can a young renter get the best value?')
st.sidebar.write('Data: HDB, MOE and OneMap via data.gov.sg')
st.sidebar.write('Latest 12 months: ' + latest['month'].min().strftime('%b %Y') + ' – ' + last_month.strftime('%b %Y'))
st.sidebar.caption('BuildingBloCS Datathon 2026 · Team CYYJ, PZM, CGT, KZP')

tab1, tab2, tab3, tab4 = st.tabs(['📈 Overview', '🚀 Fastest risers', '🔍 What drives it?', '💡 Best-value finder'])

with tab1:
    st.header('Rents surged, then levelled off')
    rent_2021 = start['monthly_rent'].median()
    rent_now = latest['monthly_rent'].median()
    col1, col2, col3 = st.columns(3)
    col1.metric('Median rent now', 'S$' + format(int(rent_now), ','))
    col2.metric('Change since 2021', '+' + str(round((rent_now - rent_2021) / rent_2021 * 100, 1)) + '%')
    col3.metric('Rentals analysed', format(len(rentals), ','))
    national = rentals.groupby('month')['monthly_rent'].median().reset_index()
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
    table = chosen[['town', 'monthly_rent_2021', 'monthly_rent_now', 'pct_change', 'n_start', 'n_latest']]
    table = table.rename(columns={'town': 'Town', 'monthly_rent_2021': '2021 median (S$)', 'monthly_rent_now': 'Latest median (S$)',
                                  'pct_change': 'Rise (%)', 'n_start': 'Rentals 2021', 'n_latest': 'Rentals latest'})
    st.dataframe(table, hide_index=True)
    st.caption('Only towns with 30+ rentals in both periods are shown.')

with tab3:
    st.header('Is distance from the city linked to faster growth? (4-room)')
    st.scatter_chart(towns, x='dist_cbd_km', y='pct_change', x_label='Distance to CBD (km)', y_label='4-room rent rise since 2021 (%)')
    r = towns['pct_change'].corr(towns['dist_cbd_km'])
    st.metric('Correlation (r)', round(r, 2))
    st.write('r goes from -1 to +1. Near +1 means both go up together, near 0 means no clear link.')
    st.info('Outer towns rose more, but they were also the cheaper towns in 2021. This shows a link, not proof of cause. (More factors in analysis.ipynb)')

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

        table = options.head(10)
        table = table[['town', 'rent_per_person', 'pct_of_salary', 'dist_cbd_km']]
        table = table.rename(columns={'town': 'Town', 'rent_per_person': 'Rent per person (S$)',
                                      'pct_of_salary': '% of your salary', 'dist_cbd_km': 'km to CBD'})
        st.dataframe(table, hide_index=True)
        st.map(options.head(5), latitude='lat', longitude='lon')

    with st.expander('How is this calculated?'):
        st.write('Rent per person = the town\'s median rent for that flat type in the last 12 months, divided by the number of '
                 'bedrooms (3-room = 2, 4-room and 5-room = 3), assuming friends share a whole flat. '
                 'We score each town\'s rent per person and distance from 0 (best) to 1 (worst), then blend the two '
                 'using how much you care about distance. The lowest blended score is the best value for you.')
