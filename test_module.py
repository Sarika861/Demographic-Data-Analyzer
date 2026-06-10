import unittest
from demographic_data_analyzer import calculate_demographic_data


class UnitTests(unittest.TestCase):

    def test_keys(self):
        result = calculate_demographic_data(False)

        self.assertIn('race_count', result)
        self.assertIn('average_age_men', result)
        self.assertIn('percentage_bachelors', result)
        self.assertIn('higher_education_rich', result)
        self.assertIn('lower_education_rich', result)
        self.assertIn('min_work_hours', result)
        self.assertIn('rich_percentage', result)
        self.assertIn('highest_earning_country', result)
        self.assertIn('highest_earning_country_percentage', result)
        self.assertIn('top_IN_occupation', result)


if __name__ == "__main__":
    unittest.main()