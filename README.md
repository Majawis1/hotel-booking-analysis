# Hotel booking cancellation analysis

This project explores hotel booking cancellations using Python and pandas.
The analysis focuses on identifying factors associated with reservation cancellations, such as:
lead time, previous cancellations, deposit type, waiting list time and room changes.

## Used technologies

- Python
- pandas
- matplotlib

## Dataset

Dataset comes from Kaggle: Hotel booking demand dataset
https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand/data

The dataset contains information about hotel reservations, customer behaviour and booking characteristics.

## Data cleaning

- handled missing values
- converted date columns into datetime format
- created new features for analysis
- filtered insignificant groups with very small sample sizes

## Main insights:

1. Longer lead time was associated with higher cancellation probability
2. Customers with previous cancellations were more likely to cancel reservation again
3. Most reservations were made without deposit, but non-refundable ones had the highest cancellation rate
4. Reservations with changed rooms had lower cancellation rate
5. Cancellation rates were the highest in spring and early summer months

## Visualisations

Dashboard from the cancellation analysis:

![Dashboard](dashboard.png)