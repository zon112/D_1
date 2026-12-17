import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title='HDB Rent Explorer', layout='wide')
st.title('HDB Rent Explorer')
st.write('Rents are rising in Singapore. This app shows **which towns and flat types rose fastest**, '
         '**what the fast risers have in common**, and **where a young renter gets the best value**.')
st.info('Our answer: cheaper outer towns rose the most as they caught up. For a fresh grad, sharing a 4-room '
        'with 2 friends in Hougang, Serangoon or Marine Parade is the best deal (about S$1,100 each a month).')

rentals = pd.read_csv('data/rentals.csv')
towns = pd.read_csv('data/town_coords.csv')
rentals['month'] = pd.to_datetime(rentals['rent_approval_date'])

# compare 2021 with the latest 12 months (Dec 2025 - Nov 2026)
start = rentals[rentals['month'] < '2022-01-01']
latest = rentals[rentals['month'] >= '2025-12-01']

# median rent and number of rentals for every town + flat type
before = start.groupby(['town', 'flat_type'])['monthly_rent'].median()
after = latest.groupby(['town', 'flat_type'])['monthly_rent'].median()
n_before = start.groupby(['town', 'flat_type'])['monthly_rent'].count()
n_after = latest.groupby(['town', 'flat_type'])['monthly_rent'].count()
growth = pd.DataFrame({'Rent in 2021 (S$)': before, 'Rent now (S$)': after,
                       'Rentals in 2021': n_before, 'Rentals now': n_after})
growth = growth.reset_index()
# only keep towns with at least 30 rentals in both periods, so the median is reliable
growth = growth[(growth['Rentals in 2021'] >= 30) & (growth['Rentals now'] >= 30)]
growth['Rent rise (%)'] = ((growth['Rent now (S$)'] - growth['Rent in 2021 (S$)']) / growth['Rent in 2021 (S$)'] * 100).round(1)
growth['Town'] = growth['town'].str.title()

tab1, tab2, tab3, tab4 = st.tabs(['1. Overview', '2. Fastest risers', '3. What is linked to it?', '4. Best-value finder'])

with tab1:
    st.subheader('How much have HDB rents gone up since 2021?')
    rent_2021 = start['monthly_rent'].median()
    rent_now = latest['monthly_rent'].median()
    col1, col2, col3 = st.columns(3)
    col1.metric('Median rent in 2021', 'S$' + str(int(rent_2021)))
    col2.metric('Median rent now (last 12 months)', 'S$' + str(int(rent_now)))
    col3.metric('Change', '+' + str(round((rent_now - rent_2021) / rent_2021 * 100)) + '%')

    monthly = rentals.groupby('month')['monthly_rent'].median()
    st.line_chart(monthly, x_label='Month', y_label='Median monthly rent (S$)')
    st.write('**What this shows:** most of the rise happened from 2021 to 2023. Since 2023 rents have only gone up a little.')
    st.caption('Each point is the median rent of all HDB flats rented out that month. Source: HDB via data.gov.sg')

with tab2:
    st.subheader('Which towns had the fastest rent increase?')
    flat = st.selectbox('Pick a flat type', ['3-ROOM', '4-ROOM', '5-ROOM', 'EXECUTIVE'], index=1)
    chosen = growth[growth['flat_type'] == flat]
    chosen = chosen.sort_values('Rent rise (%)', ascending=False)
    top = chosen.iloc[0]
    st.write('**Fastest for ' + flat + ':** ' + top['Town'] + ', up ' + str(top['Rent rise (%)']) + '% since 2021.')

    st.bar_chart(chosen.head(10), x='Town', y='Rent rise (%)', horizontal=True, sort='-Rent rise (%)',
                 x_label='', y_label='Rent rise since 2021 (%)')
    st.caption('Top 10 towns. Rise = median rent in the last 12 months vs median rent in 2021. '
               'Only towns with 30+ rentals in both periods. Source: HDB via data.gov.sg')
    st.write('All towns:')
    st.dataframe(chosen[['Town', 'Rent in 2021 (S$)', 'Rent now (S$)', 'Rent rise (%)', 'Rentals now']], hide_index=True)

with tab3:
    st.subheader('Did towns further from the city rise more?')
    four_room = growth[growth['flat_type'] == '4-ROOM']
    four_room = pd.merge(four_room, towns, on='town')
    four_room = four_room.rename(columns={'dist_cbd_km': 'Distance to Raffles Place (km)'})
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(four_room['Distance to Raffles Place (km)'], four_room['Rent rise (%)'])
    for i in four_room.index:
        ax.text(four_room.loc[i, 'Distance to Raffles Place (km)'] + 0.2, four_room.loc[i, 'Rent rise (%)'], four_room.loc[i, 'Town'], fontsize=8)
    ax.set_xlabel('Distance to Raffles Place (km)')
    ax.set_ylabel('4-room rent rise since 2021 (%)')
    ax.set_title('Towns further from the city had bigger rent rises')
    st.pyplot(fig)
    r = four_room['Rent rise (%)'].corr(four_room['Distance to Raffles Place (km)'])
    st.write('**What this shows:** each dot is a town. The further out, the bigger the rise (correlation r = '
             + str(round(r, 2)) + ', where 1 = perfect link and 0 = no link).')
    st.warning('Careful: the outer towns were also the cheaper towns in 2021, so they may just be catching up. '
               'This is a link, not proof of cause.')
    st.caption('4-room flats, 26 towns. Distance is a straight line from each town to Raffles Place. Sources: HDB, OneMap')

with tab4:
    st.subheader('Where should a young renter live?')
    st.write('We assume you share a whole flat with friends, one person per bedroom '
             '(3-room = 2 bedrooms, 4-room and 5-room = 3 bedrooms). Change the settings to see your best town.')
    col1, col2 = st.columns(2)
    salary = col1.number_input('Your monthly salary (S$)', 1000, 20000, 4400)
    flat = col1.selectbox('Flat you would share', ['3-ROOM', '4-ROOM', '5-ROOM'], index=1)
    budget = col2.slider('Most you can pay per person (S$)', 500, 2500, 1300)
    care = col2.slider('How much do you care about being near the city? (0 = only price matters)', 0, 100, 50)

    options = growth[growth['flat_type'] == flat].copy()
    options['bedrooms'] = 3
    if flat == '3-ROOM':
        options['bedrooms'] = 2
    options['Rent per person (S$)'] = (options['Rent now (S$)'] / options['bedrooms']).round()
    options = options[options['Rent per person (S$)'] <= budget]
    options = pd.merge(options, towns, on='town')

    if len(options) == 0:
        st.error('No towns fit this budget. Try a higher budget or a bigger flat.')
    else:
        # score each town from 0 (best) to 1 (worst) on price and on distance, then mix them using the slider
        price_score = (options['Rent per person (S$)'] - options['Rent per person (S$)'].min()) / (options['Rent per person (S$)'].max() - options['Rent per person (S$)'].min())
        distance_score = (options['dist_cbd_km'] - options['dist_cbd_km'].min()) / (options['dist_cbd_km'].max() - options['dist_cbd_km'].min())
        options['score'] = (1 - care / 100) * price_score + (care / 100) * distance_score
        options['% of your salary'] = (options['Rent per person (S$)'] / salary * 100).round(1)
        options['Distance to city (km)'] = options['dist_cbd_km']
        options = options.sort_values('score')

        best = options.iloc[0]
        st.success('Best value for you: **' + best['Town'] + '**, S$' + str(int(best['Rent per person (S$)']))
                   + ' per person a month (' + str(best['% of your salary']) + '% of your salary)')
        if best['% of your salary'] > 30:
            st.warning('This is more than 30% of your salary, which is a common limit for rent.')
        st.write('Your top 10 towns, best first:')
        st.dataframe(options[['Town', 'Rent per person (S$)', '% of your salary', 'Distance to city (km)']].head(10), hide_index=True)
        st.write('Where your top 5 towns are:')
        st.map(options.head(5), latitude='lat', longitude='lon')
        st.caption('Rent = median rent in the last 12 months. Sources: HDB, OneMap')

st.divider()
st.caption('Data: HDB Renting Out of Flats, HDB Property Information, MOE Graduate Employment Survey (data.gov.sg) and OneMap (SLA). Accessed 14 Dec 2026.')
