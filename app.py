import streamlit as st
import pandas as pd

st.title('🏠 HDB Rent Explorer')
st.write('Where are HDB rents rising fastest, and where can a young renter get the best value?')

rentals = pd.read_csv('data/rentals.csv')
towns = pd.read_csv('data/town_coords.csv')

# 2021 vs the latest 12 months (Dec 2025 - Nov 2026)
start = rentals[rentals['rent_approval_date'] < '2022-01']
latest = rentals[rentals['rent_approval_date'] >= '2025-12']

# median rent and number of rentals for every town + flat type
before = start.groupby(['town', 'flat_type'])['monthly_rent'].median()
after = latest.groupby(['town', 'flat_type'])['monthly_rent'].median()
n_before = start.groupby(['town', 'flat_type'])['monthly_rent'].count()
n_after = latest.groupby(['town', 'flat_type'])['monthly_rent'].count()
growth = pd.DataFrame({'rent_2021': before, 'rent_now': after, 'rentals_2021': n_before, 'rentals_now': n_after})
growth = growth.reset_index()
growth = growth[(growth['rentals_2021'] >= 30) & (growth['rentals_now'] >= 30)]
growth['rise_%'] = ((growth['rent_now'] - growth['rent_2021']) / growth['rent_2021'] * 100).round(1)

tab1, tab2, tab3, tab4 = st.tabs(['Overview', 'Fastest risers', 'Distance', 'Best-value finder'])

with tab1:
    col1, col2 = st.columns(2)
    col1.metric('Median rent in 2021', 'S$' + str(int(start['monthly_rent'].median())))
    col2.metric('Median rent now', 'S$' + str(int(latest['monthly_rent'].median())))
    monthly = rentals.groupby('rent_approval_date')['monthly_rent'].median()
    st.line_chart(monthly)
    st.caption('Median monthly rent of all HDB flats rented out. Source: HDB via data.gov.sg')

with tab2:
    flat = st.selectbox('Flat type', ['3-ROOM', '4-ROOM', '5-ROOM', 'EXECUTIVE'], index=1)
    chosen = growth[growth['flat_type'] == flat]
    chosen = chosen.sort_values('rise_%', ascending=False)
    st.bar_chart(chosen.head(10), x='town', y='rise_%', sort='-rise_%')
    st.dataframe(chosen, hide_index=True)
    st.caption('Rise in median rent from 2021 to now. Only towns with 30+ rentals in both periods.')

with tab3:
    four_room = growth[growth['flat_type'] == '4-ROOM']
    four_room = pd.merge(four_room, towns, on='town')
    st.scatter_chart(four_room, x='dist_cbd_km', y='rise_%')
    r = four_room['rise_%'].corr(four_room['dist_cbd_km'])
    st.write('Correlation (r) between distance to the CBD and 4-room rent rise:', round(r, 2))
    st.info('Towns further out rose more. But they were also the cheaper towns, so this is a link, not proof.')

with tab4:
    salary = st.number_input('Your monthly salary (S$)', 1000, 20000, 4400)
    flat = st.selectbox('Flat you would share with friends', ['3-ROOM', '4-ROOM', '5-ROOM'], index=1)
    budget = st.slider('Max rent per person (S$)', 500, 2500, 1300)
    care = st.slider('How much do you care about being near the city? (%)', 0, 100, 30)

    options = growth[growth['flat_type'] == flat].copy()
    options['bedrooms'] = 3
    if flat == '3-ROOM':
        options['bedrooms'] = 2
    options['rent_per_person'] = (options['rent_now'] / options['bedrooms']).round()
    options = options[options['rent_per_person'] <= budget]
    options = pd.merge(options, towns, on='town')

    if len(options) == 0:
        st.write('No towns fit this budget. Try a higher budget.')
    else:
        # score each town from 0 (best) to 1 (worst) on price and on distance, then mix them
        price_score = (options['rent_per_person'] - options['rent_per_person'].min()) / (options['rent_per_person'].max() - options['rent_per_person'].min())
        distance_score = (options['dist_cbd_km'] - options['dist_cbd_km'].min()) / (options['dist_cbd_km'].max() - options['dist_cbd_km'].min())
        options['score'] = (1 - care / 100) * price_score + (care / 100) * distance_score
        options['%_of_salary'] = (options['rent_per_person'] / salary * 100).round(1)
        options = options.sort_values('score')

        best = options.iloc[0]
        st.success('Best value: ' + best['town'] + ', S$' + str(int(best['rent_per_person'])) + ' per person (' + str(best['%_of_salary']) + '% of your salary)')
        if best['%_of_salary'] > 30:
            st.warning('This is more than 30% of your salary.')
        st.dataframe(options[['town', 'rent_per_person', '%_of_salary', 'dist_cbd_km']].head(10), hide_index=True)
        st.map(options.head(5), latitude='lat', longitude='lon')
