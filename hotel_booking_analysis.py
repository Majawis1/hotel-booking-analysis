import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv(r'hotel_bookings.csv')

#cleaning

df['children'] = df['children'].fillna(int(df['children'].mean()))
df['company'] = df['company'].fillna('individual')
df['agent'] = df['agent'].fillna('individual')


df['arrival_date_month'] = pd.to_datetime(df['arrival_date_month'], format='%B').dt.month

df.rename(columns = {'arrival_date_year' :'year',
                        'arrival_date_month':'month',
                         'arrival_date_day_of_month' : 'day'}, inplace=True)

df['arrival_date'] = pd.to_datetime(df[['year', 'month', 'day']])


how_many_per_month= df['month'].value_counts().sort_index()
cancellations_per_month = df.groupby('month')['is_canceled'].sum()

monthly_cancellation_rate = round(cancellations_per_month / how_many_per_month, 3)

monthly_cancellation_rate.plot(kind='bar')
plt.title('monthly cancellation rate')
plt.xlabel('month')
plt.xticks(rotation=45)
plt.ylim([0.3, 0.45])
plt.show()

#cancellations are the most often in months: 4, 5 and 6


type_of_hotel = df.groupby('hotel')['children'].mean().round(2)
print(type_of_hotel)

#it is most likely to book a resort hotel by families with children


all_clients = df['customer_type'].count()
types = df['customer_type'].value_counts()

share = round(types / all_clients, 3)
print(share)

#most clients are transient - 75% and only 3,4% are from contracts


filtered_adr = df[df['adr'] >= 0]

plt.figure()
monthly_price = filtered_adr.groupby('month')['adr'].mean().plot(kind='bar', color='orange')
plt.title('average price per month')
plt.xlabel('months')
plt.ylabel('price')
plt.show()

#high season is in months 6,7,8 and the price is the highest then



#PLOTS
#1

fig, axes = plt.subplots(3,2, figsize=(15,10))
corr = df.groupby('is_canceled')['lead_time'].mean()
corr.plot(kind='bar', color='red', ax=axes[0,0])
axes[0,0].set_title('Lead time')
axes[0,0].set_xlabel('is canceled')
axes[0,0].set_ylabel('lead time in days')
axes[0,0].set_xticks([0,1])
axes[0,0].set_xticklabels(['No', 'Yes'])
axes[0,0].tick_params(axis='x', rotation=45)

#the earlier the booking has been made the more common cancellation is

#2
#does previous cancellation affects current cancellation?

stats = df.groupby('previous_cancellations')['is_canceled'].agg(['mean', 'count'])

#only significant stats
filtered = stats[stats['count'] >10]

filtered['mean'].plot(kind='bar', color='green', ax=axes[0,1])
axes[0,1].set_title('Previous cancellations')
axes[0,1].set_xlabel('Number of previous cancellations')
axes[0,1].set_ylabel('probability of cancellation')
axes[0,1].tick_params(axis='x', rotation=45)

#customers with a high number of previous cancellations are much more likely to cancel the current reservation

#3
waiting = df.groupby('is_canceled')['days_in_waiting_list'].mean()
waiting.plot(kind='bar', ax=axes[1,0])
axes[1,0].set_title('Days in waiting list')
axes[1,0].set_xlabel('is canceled')
axes[1,0].set_ylabel('Days in waiting list')
axes[1,0].set_xticks([0.0, 1.0])
axes[1,0].set_xticklabels(['No', 'Yes'])
axes[1,0].tick_params(axis='x', rotation=45)

#clients who canceled their reservations had more time on waiting list on average

#4
df['room_changed'] = df['assigned_room_type'] != df['reserved_room_type']

cancellation_due_changes = df.groupby('room_changed')['is_canceled'].mean()

cancellation_due_changes.plot(kind='bar', color='orange', ax=axes[1,1])
axes[1,1].set_title('Room changes')
axes[1,1].set_xlabel('Room changed')
axes[1,1].set_ylabel('Cancellation rate')
axes[1,1].set_xticks([0,1]) 
axes[1,1].set_xticklabels(['No room changed', 'Room changed'])
axes[1,1].tick_params(axis='x', rotation=45)


#there is a negative correlation between changed room type and cancellation but it doesn't explain causation
#negative relationship can be a result of changing rooms mostly only for confirmed clients 
#or changed room can be more satisfying than the previous one

#5

deposit_and_cancellation = df.groupby('deposit_type')['is_canceled'].agg(['mean', 'count'])
significant = deposit_and_cancellation[deposit_and_cancellation['count'] > 10000]

significant['mean'].plot(kind = 'bar', color='purple', ax=axes[2,0])
axes[2,0].set_title('Type of deposit')
axes[2,0].set_ylabel('Cancellation rate')
axes[2,0].set_xlabel('Type of deposit')
axes[2,0].tick_params(axis='x', rotation=45)

#most clients choose reservations without deposit, however most cancellations had non refundable reservations, but it doesn't explain causation

axes[2,1].clear()
axes[2,1].axis('off')

plt.tight_layout()
plt.savefig('dashboard.png')
plt.show()


###
#Main insights:

# 1. Longer lead time was associated with higher cancellation probability
# 2. Customers with previous cancellations were more likely to cancel reservation again
# 3. Most reservations were made without deposit, but non-refundable ones had the highest cancellation rate
# 4. Reservations with changed rooms had lower cancellation rate
# 5. Cancellation rates were the highest in spring and early summer months

###