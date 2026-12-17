import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title('HDB Rent Explorer')
st.write('Which HDB towns had the fastest rent increase since 2021, and where should a fresh grad rent?')

rentals = pd.read_csv('data/rentals.csv')
towns = pd.read_csv('data/town_coords.csv')
rentals['month'] = pd.to_datetime(rentals['rent_approval_date'])

# 2021 vs the latest 12 months (Dec 2025 - Nov 2026)
start = rentals[rentals['month'] < '2022-01-01']
latest = rentals[rentals['month'] >= '2025-12-01']

# median rent and number of rentals for each town + flat type
growth = pd.DataFrame({
    'rent_2021': start.groupby(['town', 'flat_type'])['monthly_rent'].median(),
    'rent_now': latest.groupby(['town', 'flat_type'])['monthly_rent'].median(),
    'rentals_2021': start.groupby(['town', 'flat_type'])['monthly_rent'].count(),
    'rentals_now': latest.groupby(['town', 'flat_type'])['monthly_rent'].count()})
growth = growth.reset_index()
growth = growth[(growth['rentals_2021'] >= 30) & (growth['rentals_now'] >= 30)]
growth['rise_%'] = ((growth['rent_now'] - growth['rent_2021']) / growth['rent_2021'] * 100).round(1)

tab1, tab2, tab3, tab4 = st.tabs(['Overview', 'Fastest risers', 'What is linked to it?', 'Best value finder'])

with tab1:
    st.header('Rent over time')
    col1, col2 = st.columns(2)
    col1.metric('Median rent in 2021', 'S$' + str(int(start['monthly_rent'].median())))
    col2.metric('Median rent now', 'S$' + str(int(latest['monthly_rent'].median())))
    monthly = rentals.groupby('month')['monthly_rent'].median()
    st.line_chart(monthly, x_label='Month', y_label='Median rent (S$)')
    st.write('Rent went up 52% since 2021, but most of it was from 2021 to 2023.')

with tab2:
    st.header('Fastest rising towns')
    flat = st.selectbox('Flat type', ['3-ROOM', '4-ROOM', '5-ROOM', 'EXECUTIVE'], index=1)
    chosen = growth[growth['flat_type'] == flat].sort_values('rise_%', ascending=False)
    st.bar_chart(chosen.head(10), x='town', y='rise_%', horizontal=True, sort='-rise_%',
                 x_label='', y_label='Rent rise since 2021 (%)')
    st.write('Top 10 towns (only towns with at least 30 rentals in both periods)')
    st.dataframe(chosen[['town', 'rent_2021', 'rent_now', 'rise_%']], hide_index=True)

with tab3:
    st.header('Did towns further from the city rise more?')
    four_room = growth[growth['flat_type'] == '4-ROOM']
    four_room = pd.merge(four_room, towns, on='town')
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(four_room['dist_cbd_km'], four_room['rise_%'])
    for i in four_room.index:
        ax.text(four_room.loc[i, 'dist_cbd_km'] + 0.2, four_room.loc[i, 'rise_%'], four_room.loc[i, 'town'], fontsize=7)
    ax.set_xlabel('Distance to Raffles Place (km)')
    ax.set_ylabel('4-room rent rise since 2021 (%)')
    st.pyplot(fig)
    r = four_room['dist_cbd_km'].corr(four_room['rise_%'])
    st.write('Correlation r = ' + str(round(r, 2)) + '. Further towns rose more, but they were also the cheaper towns, '
             'so we think they were catching up. This is a link, not proof.')

with tab4:
    st.header('Best value finder')
    st.write('Assumes you share a flat, 1 person per bedroom (3-room = 2 bedrooms, 4 and 5-room = 3).')
    salary = st.number_input('Monthly salary (S$)', 1000, 20000, 4400)
    flat = st.selectbox('Flat to share', ['3-ROOM', '4-ROOM', '5-ROOM'], index=1)
    budget = st.slider('Max rent per person (S$)', 500, 2500, 1300)
    care = st.slider('How much do you care about being near the city? (0 = only price)', 0, 100, 50)

    options = growth[growth['flat_type'] == flat].copy()
    bedrooms = 3
    if flat == '3-ROOM':
        bedrooms = 2
    options['rent_per_person'] = (options['rent_now'] / bedrooms).round()
    options = options[options['rent_per_person'] <= budget]
    options = pd.merge(options, towns, on='town')

    if len(options) == 0:
        st.write('No towns fit this budget, try a higher budget.')
    else:
        # price and distance scores from 0 (best) to 1 (worst), mixed using the slider
        price_score = (options['rent_per_person'] - options['rent_per_person'].min()) / (options['rent_per_person'].max() - options['rent_per_person'].min())
        distance_score = (options['dist_cbd_km'] - options['dist_cbd_km'].min()) / (options['dist_cbd_km'].max() - options['dist_cbd_km'].min())
        options['score'] = (1 - care / 100) * price_score + (care / 100) * distance_score
        options['%_of_salary'] = (options['rent_per_person'] / salary * 100).round(1)
        options = options.sort_values('score')

        best = options.iloc[0]
        st.subheader('Best value: ' + best['town'])
        st.write('S$' + str(int(best['rent_per_person'])) + ' per person, which is ' + str(best['%_of_salary']) + '% of your salary.')
        if best['%_of_salary'] > 30:
            st.write('This is more than 30% of your salary.')
        st.dataframe(options[['town', 'rent_per_person', '%_of_salary', 'dist_cbd_km']].head(10), hide_index=True)
        st.map(options.head(5), latitude='lat', longitude='lon')

st.caption('Data: HDB Renting Out of Flats and MOE Graduate Employment Survey (data.gov.sg), OneMap (SLA).')
