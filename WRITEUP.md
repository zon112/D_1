# Write-up

We wanted to answer a question that matters to young people: where should a fresh graduate rent, now that HDB rents have risen so much? We used HDB's record of every approved rental since 2021, compared each town's median rent in 2021 with the latest 12 months, and then tested what the fastest-rising towns had in common. To make the answer useful for a young renter, we added graduate salaries from MOE and each town's distance to the city centre from OneMap.

Our first challenge was messy and missing data. HDB hides median rents when there are fewer than 20 rentals, so about half of the median rent table was blank. We left those gaps empty instead of guessing, and we only compared towns that had at least 30 rentals in both periods. We also found 644 extreme rents and 1,742 identical rows. We kept them, because we used medians and the rows could be real.

Our second challenge was joining datasets. The rental data has no flat age, so we matched each rental to HDB's list of blocks using the block number and street name. 99.91% matched, and we checked that no rows were duplicated.

Our third challenge was not overclaiming. Distance, cheap rents and newer flats all moved together, so we described them as one "catch-up" pattern instead of three causes. Our idea that new supply would slow rents turned out to be wrong, and we reported that too.
