import streamlit as st
import pandas as pd

st.set_page_config(page_title='HDB Rent Explorer', page_icon='🏠', layout='wide')


@st.cache_data
def load_data():
    rentals = pd.read_csv('data/rentals.csv')
    rentals['month'] = pd.to_datetime(rentals['rent_approval_date'])
    rentals['year'] = rentals['month'].dt.year
    rentals['town'] = rentals['town'].str.strip()
    rentals['street_name'] = rentals['street_name'].str.strip()

    blocks = pd.read_csv('data/blocks.csv')
    blocks = blocks[blocks['residential'] == 'Y']
    blocks['sold_units'] = blocks['total_dwelling_units'] - blocks['1room_rental'] - blocks['2room_rental'] - blocks['3room_rental'] - blocks['other_room_rental']
    blocks = blocks.rename(columns={'blk_no': 'block', 'street': 'street_name', 'bldg_contract_town': 'town'})
    blocks['street_name'] = blocks['street_name'].str.strip()
    blocks['town'] = blocks['town'].replace({'AMK': 'ANG MO KIO', 'BB': 'BUKIT BATOK', 'BD': 'BEDOK', 'BH': 'BISHAN', 'BM': 'BUKIT MERAH',
                                             'BP': 'BUKIT PANJANG', 'BT': 'BUKIT TIMAH', 'CCK': 'CHOA CHU KANG', 'CL': 'CLEMENTI', 'CT': 'CENTRAL',
                                             'GL': 'GEYLANG', 'HG': 'HOUGANG', 'JE': 'JURONG EAST', 'JW': 'JURONG WEST', 'KWN': 'KALLANG/WHAMPOA',
                                             'MP': 'MARINE PARADE', 'PG': 'PUNGGOL', 'PRC': 'PASIR RIS', 'QT': 'QUEENSTOWN', 'SB': 'SEMBAWANG',
                                             'SGN': 'SERANGOON', 'SK': 'SENGKANG', 'TAP': 'TAMPINES', 'TG': 'TENGAH', 'TP': 'TOA PAYOH',
                                             'WL': 'WOODLANDS', 'YS': 'YISHUN'})
    rentals = pd.merge(rentals, blocks[['block', 'street_name', 'year_completed']], on=['block', 'street_name'], how='left')
    rentals['flat_age'] = rentals['year'] - rentals['year_completed']

    coords = pd.read_csv('data/town_coords.csv')
    ges = pd.read_csv('data/ges.csv')
    ges['gross_monthly_median'] = pd.to_numeric(ges['gross_monthly_median'], errors='coerce')
    ges = ges[ges['year'] == ges['year'].max()]
    grad_salary = int(ges['gross_monthly_median'].median())
    return rentals, blocks, coords, grad_salary


rentals, blocks, coords, grad_salary = load_data()

# The two periods we compare: 2021 and the latest 12 months
last_month = rentals['month'].max()
latest = rentals[rentals['month'] >= last_month - pd.DateOffset(months=11)]
start = rentals[rentals['year'] == 2021]

# Growth for every town + flat type (only groups with 30+ rentals in both periods)
start_rent = start.groupby(['town', 'flat_type'])['monthly_rent'].median().reset_index()
start_rent = start_rent.rename(columns={'monthly_rent': 'rent_start'})
start_count = start.groupby(['town', 'flat_type'])['monthly_rent'].count().reset_index()
start_count = start_count.rename(columns={'monthly_rent': 'n_start'})
latest_rent = latest.groupby(['town', 'flat_type'])['monthly_rent'].median().reset_index()
latest_rent = latest_rent.rename(columns={'monthly_rent': 'rent_latest'})
latest_count = latest.groupby(['town', 'flat_type'])['monthly_rent'].count().reset_index()
latest_count = latest_count.rename(columns={'monthly_rent': 'n_latest'})
growth = pd.merge(start_rent, start_count, on=['town', 'flat_type'])
growth = pd.merge(growth, latest_rent, on=['town', 'flat_type'])
growth = pd.merge(growth, latest_count, on=['town', 'flat_type'])
growth = growth[(growth['n_start'] >= 30) & (growth['n_latest'] >= 30)]
growth['pct_change'] = ((growth['rent_latest'] - growth['rent_start']) / growth['rent_start'] * 100).round(1)

# One row per town for 4-room flats: growth and the four factors
features = growth[growth['flat_type'] == '4-ROOM']
features = pd.merge(features, coords[['town', 'dist_cbd_km']], on='town', how='left')
flat_age = latest.groupby('town')['flat_age'].median().reset_index()
features = pd.merge(features, flat_age, on='town', how='left')
total_sold = blocks.groupby('town')['sold_units'].sum().reset_index()
new_blocks = blocks[(blocks['year_completed'] >= 2016) & (blocks['year_completed'] <= 2021)]
new_sold = new_blocks.groupby('town')['sold_units'].sum().reset_index()
new_sold = new_sold.rename(columns={'sold_units': 'new_sold'})
supply = pd.merge(total_sold, new_sold, on='town', how='left')
supply['new_sold'] = supply['new_sold'].fillna(0)
supply['new_supply_share'] = (supply['new_sold'] / supply['sold_units'] * 100).round(1)
features = pd.merge(features, supply[['town', 'new_supply_share']], on='town', how='left')

# Rent per person when friends share a whole flat (latest 12 months)
value = latest_rent.copy()
value = pd.merge(value, latest_count, on=['town', 'flat_type'])
value = value[(value['n_latest'] >= 30) & (value['flat_type'].isin(['3-ROOM', '4-ROOM', '5-ROOM']))]
value['bedrooms'] = 3
value.loc[value['flat_type'] == '3-ROOM', 'bedrooms'] = 2
value['rent_per_person'] = (value['rent_latest'] / value['bedrooms']).round(0)
value = pd.merge(value, coords, on='town', how='left')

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
    table = chosen[['town', 'rent_start', 'rent_latest', 'pct_change', 'n_start', 'n_latest']]
    table = table.rename(columns={'town': 'Town', 'rent_start': '2021 median (S$)', 'rent_latest': 'Latest median (S$)',
                                  'pct_change': 'Rise (%)', 'n_start': 'Rentals 2021', 'n_latest': 'Rentals latest'})
    st.dataframe(table, hide_index=True)
    st.caption('Only towns with 30+ rentals in both periods are shown.')

with tab3:
    st.header('What is linked to faster rent growth? (4-room flats)')
    factors = {'Distance to CBD (km)': 'dist_cbd_km', '2021 rent (S$)': 'rent_start',
               'Median flat age (years)': 'flat_age', 'New-supply share (%)': 'new_supply_share'}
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
