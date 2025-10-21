import os
import time
from enum import Enum
from datetime import datetime, timedelta
from .decorators import measure_time


class SnowFlakeQuery:
    def __init__(self, session):
        self.session = session

    @measure_time
    def run_query(self, query_insert):
        try:
            data = self.session.sql(query_insert).collect()
            return data
        except Exception as e:
            print(e)
            return None


class LogAnalytics:
    def __init__(self, session):
        self.session = session

    @staticmethod
    def get_formated_day(days):
        cdate = datetime.now()
        day_date = cdate + timedelta(days=days)
        formated_date = day_date.strftime("%Y-%m-%d")
        weekday = day_date.strftime("%A")
        return formated_date, cdate, weekday

    def set_log_data(self, days, result, total_time, data_type, step, description):
        data = {}
        data["result"] = result
        data["step"] = step
        data["description"] = description
        data["total_time"] = total_time
        day, cdate, weekday = self.get_formated_day(days)
        data["day"] = day
        data["cdate"] = cdate
        data["weekday"] = weekday
        data["data_type"] = data_type
        return data

    def log(self, data):
        result = data.get("result")

        try:
            inserted_rows = result[0][0]
        except Exception as e:
            inserted_rows = 0

        try:
            updated_rows = result[0][1]
        except Exception as e:
            updated_rows = 0

        try:
            deleted_rows = result[0][2]
        except Exception as e:
            deleted_rows = 0

        query_insert = f"""
            INSERT INTO LOG_EXPORT (step, description, total_duration, inserted_rows, updated_rows, deleted_rows, day, weekday, data_type, created_at)
            VALUES ('{data['step']}', '{data['description']}', {data['total_time']:.4f}, {inserted_rows}, {updated_rows}, {deleted_rows}, '{data['day']}', '{data['weekday']}', '{data['data_type']}', '{data['cdate'].isoformat()}');
        """

        try:
            data = self.session.sql(query_insert).collect()
        except Exception as e:
            print(e)


class DataType(Enum):
    BANNER = "banner"
    PRODUCT = "product"
    STORE = "store"
    SURROGATE_PRODUCT = "surrogate_product"
