import pandas as pd

def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv("adult.data.csv")

    # 1) How many of each race are represented
    race_count = df['race'].value_counts()

    # 2) Average age of men
    average_age_men = round(df.loc[df['sex'] == 'Male', 'age'].mean(), 1)

    # 3) Percentage of people who have a Bachelor's degree
    percentage_bachelors = round(
        (df['education'].eq('Bachelors').mean() * 100), 1
    )

    # 4) With and without advanced education (Bachelors, Masters, Doctorate)
    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    lower_education = ~higher_education

    # 5) Percentages with salary >50K
    higher_education_rich = round(
        (df[higher_education]['salary'].eq('>50K').mean() * 100), 1
    )
    lower_education_rich = round(
        (df[lower_education]['salary'].eq('>50K').mean() * 100), 1
    )

    # 6) Minimum hours per week
    min_work_hours = int(df['hours-per-week'].min())

    # 7) % of rich among those who work minimum hours
    min_workers = df['hours-per-week'] == min_work_hours
    rich_percentage = round(
        (df[min_workers]['salary'].eq('>50K').mean() * 100), 1
    )

    # 8) Country with highest % earning >50K
    #    (count of >50K per country) / (total count per country)
    rich_by_country = df[df['salary'] == '>50K']['native-country'].value_counts()
    total_by_country = df['native-country'].value_counts()
    pct_rich_country = (rich_by_country / total_by_country * 100).dropna()

    highest_earning_country = pct_rich_country.idxmax()
    highest_earning_country_percentage = round(pct_rich_country.max(), 1)

    # 9) Most popular occupation for >50K in India
    top_IN_occupation = (
        df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
        ['occupation']
        .value_counts()
        .idxmax()
    )

    # Optional printing
    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
