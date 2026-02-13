import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#Load datasets
zhvi_df = pd.read_csv("Metro_ZHVI.csv")
zori_df = pd.read_csv("Metro_ZORI.csv")

#Convert date columns into rows
def clean_datasets(df, value_name):
    #Define the non-date columns
    id_vars = ["RegionID", "SizeRank", "RegionName", "RegionType", "StateName"]
    #Pivot the datasets
    melted_df = df.melt(id_vars=id_vars, var_name="Date", value_name=value_name)
    #Convert "date" columns to datetime objects
    melted_df['Date'] = pd.to_datetime(melted_df['Date'])
    #Filter collected data from January 2015 to December 2025
    start_date = "2015-01-01"
    end_date = "2025-12-31"

    mask = (melted_df['Date'] >= start_date) & (melted_df['Date'] <= end_date)
    filtered_df = melted_df.loc[mask]
    
    return filtered_df

#Call the function
clean_zhvi = clean_datasets(zhvi_df, "HomeValue")
clean_zori = clean_datasets(zori_df, "RentValue")

#Merge datasets
merged_df = pd.merge(clean_zhvi, clean_zori[["RegionID", "Date", "RentValue"]], on=["RegionID", "Date"], how="inner")

#Drop NULL values
merged_df = merged_df.dropna(subset=["HomeValue", "RentValue"])

# Sort by City and Date for cleanliness
merged_df = merged_df.sort_values(by=['RegionName', 'Date'])

#Verify if the datasets have successfully merged
print(merged_df.head())

#Calculate Price-to-Rent ratio (HomeValue / (MonthlyRent * 12))
merged_df["Ratio"] = merged_df["HomeValue"] / (merged_df["RentValue"] * 12)
print(merged_df[['RegionName', 'Date', 'HomeValue', 'RentValue', 'Ratio']].head())


#Price-to-rent ratios national
#Filter for the entire country
us_data = merged_df[merged_df["RegionName"] == "United States"]

#Plot 1
plt.figure(figsize=(12, 6))
sns.lineplot(data=us_data, x="Date", y="Ratio", linewidth=3, color="black")
plt.title("US National Price-to-Rent Ratio", fontsize=20)
plt.axhline(y=15, color="green", linestyle="--", label="Buy")
plt.axhline(y=20, color="red", linestyle="--", label="Rent")
plt.xlabel("Year", fontsize=12)
plt.ylabel("Ratio", fontsize=12)
plt.legend()
plt.show()

#Price-to-ratios of a specific city
city_name = "Tampa, FL" 
#Filter the data for that city
city_data = merged_df[merged_df["RegionName"] == city_name]

#Plot 2
plt.figure(figsize=(12, 6))
sns.lineplot(data=city_data, x="Date", y="Ratio", linewidth=3, color="black")
plt.axhline(y=15, color="green", linestyle="--", label="Buy")
plt.axhline(y=20, color="red", linestyle="--", label="Rent")
plt.title(f"Price-to-Rent Ratio in {city_name}", fontsize=16)
plt.xlabel("Year", fontsize=12)
plt.ylabel("Ratio", fontsize=12)
plt.legend()
plt.show()

