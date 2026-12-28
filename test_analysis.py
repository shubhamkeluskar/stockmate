import unittest
import pandas as pd

from analysis import (
    calculate_restock,
    get_priority,
    validate_data,
    generate_recommendations,
    get_summary,
    load_data
)


class TestStockMate(unittest.TestCase):

    def setUp(self):

        self.data = pd.DataFrame([
            {
                "product_id": "T001",
                "product_name": "Test Chocolate",
                "category": "Chocolate",
                "visible_stock": "2",
                "unit": "bar",
                "observation_date": "2026-12-28",
                "source_photo": "test.jpg"
            }
        ])


    def test_normal_restock(self):

        result = calculate_restock(3, 10)

        self.assertEqual(result, 7)


    def test_excess_stock(self):

        result = calculate_restock(15, 10)

        self.assertEqual(result, 0)


    def test_equal_stock(self):

        result = calculate_restock(10, 10)

        self.assertEqual(result, 0)


    def test_out_of_stock(self):

        result = get_priority(0, 10)

        self.assertEqual(result, "Out of Stock")


    def test_high_priority(self):

        result = get_priority(3, 10)

        self.assertEqual(result, "High")


    def test_medium_priority(self):

        result = get_priority(6, 10)

        self.assertEqual(result, "Medium")


    def test_low_priority(self):

        result = get_priority(8, 10)

        self.assertEqual(result, "Low")


    def test_sufficient_stock(self):

        result = get_priority(10, 10)

        self.assertEqual(result, "Sufficient")


    def test_negative_stock(self):

        self.data.loc[0, "visible_stock"] = "-5"

        valid_data, errors = validate_data(self.data)

        self.assertTrue(valid_data.empty)
        self.assertEqual(len(errors), 1)


    def test_invalid_stock(self):

        self.data.loc[0, "visible_stock"] = "abc"

        valid_data, errors = validate_data(self.data)

        self.assertTrue(valid_data.empty)
        self.assertEqual(len(errors), 1)


    def test_missing_product_name(self):

        self.data.loc[0, "product_name"] = ""

        valid_data, errors = validate_data(self.data)

        self.assertTrue(valid_data.empty)
        self.assertEqual(len(errors), 1)


    def test_duplicate_product(self):

        duplicate_data = pd.concat(
            [self.data, self.data],
            ignore_index=True
        )

        valid_data, errors = validate_data(duplicate_data)

        self.assertEqual(len(valid_data), 1)
        self.assertEqual(len(errors), 1)


    def test_invalid_date(self):

        self.data.loc[0, "observation_date"] = "2026-15-50"

        valid_data, errors = validate_data(self.data)

        self.assertTrue(valid_data.empty)
        self.assertEqual(len(errors), 1)


    def test_invalid_category(self):

        self.data.loc[0, "category"] = "Unknown"

        valid_data, errors = validate_data(self.data)

        self.assertTrue(valid_data.empty)
        self.assertEqual(len(errors), 1)


    def test_festival_mode(self):

        valid_data, errors = validate_data(self.data)

        result = generate_recommendations(
            valid_data,
            festival_mode=True,
            festival_increase=25
        )

        self.assertEqual(result.iloc[0]["target_stock"], 8)
        self.assertEqual(result.iloc[0]["restock_quantity"], 6)


    def test_normal_mode(self):

        valid_data, errors = validate_data(self.data)

        result = generate_recommendations(valid_data)

        self.assertEqual(result.iloc[0]["target_stock"], 6)
        self.assertEqual(result.iloc[0]["restock_quantity"], 4)


    def test_missing_file(self):

        with self.assertRaises(ValueError):

            load_data("missing_inventory_file.csv")


    def test_inventory_summary(self):

        valid_data, errors = validate_data(self.data)

        result = generate_recommendations(valid_data)

        summary = get_summary(result)

        self.assertEqual(summary["total_products"], 1)
        self.assertEqual(summary["needs_restock"], 1)
        self.assertEqual(summary["total_restock_units"], 4)


if __name__ == "__main__":
    unittest.main()