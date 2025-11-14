import holidays
import pandas as pd


country = "PL"
languages = ("pl", "en_US")
year_beg = 2020
year_end = 2030

kwargs = {
    "country": country,
    "years": range(year_beg, year_end + 1),
}

holidays_dicts = {}
for language in languages:
    holidays_dict = holidays.country_holidays(
        language=language,
        **kwargs,
    )
    holidays_dicts[language] = holidays_dict

holidays_frame = pd.DataFrame(holidays_dicts)
holidays_frame.rename_axis(
    index="date",
    inplace=True,
)
holidays_frame.to_csv("data/holidays.csv")
