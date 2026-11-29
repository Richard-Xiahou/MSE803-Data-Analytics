from typing import Dict, List, Tuple
import pandas as pd


class SalesAnalyzer:
    """销售数据描述性分析类，封装统计指标计算与报表输出。"""

    REQUIRED_COLUMNS = ("month", "sales_k", "sold_product")

    def __init__(self, data: pd.DataFrame) -> None:
        self._validate_data(data)
        # 复制一份数据避免外部修改污染内部状态，并计算每月单品均价（单位：$）
        self.df: pd.DataFrame = data.copy()
        self.df["avg_product_price"] = (
            self.df["sales_k"] * 1000
        ) / self.df["sold_product"]

    def _validate_data(self, data: pd.DataFrame) -> None:
        """校验输入 DataFrame 是否包含必要字段且销量不为 0。"""
        missing = [col for col in self.REQUIRED_COLUMNS if col not in data.columns]
        if missing:
            raise ValueError(f"缺少必要列: {missing}")
        if data.empty:
            raise ValueError("输入数据不能为空")
        if (data["sold_product"] == 0).any():
            raise ZeroDivisionError("sold_product 包含 0，无法计算单品平均售价")

    def get_average_sales(self) -> float:
        """返回平均销售额（单位：$k）。"""
        return float(self.df["sales_k"].mean())

    def get_highest_sales(self) -> Tuple[str, float]:
        """返回最高销售额的月份与金额（单位：$k）。"""
        idx = self.df["sales_k"].idxmax()
        return str(self.df.loc[idx, "month"]), float(self.df.loc[idx, "sales_k"])

    def get_lowest_sales(self) -> Tuple[str, float]:
        """返回最低销售额的月份与金额（单位：$k）。"""
        idx = self.df["sales_k"].idxmin()
        return str(self.df.loc[idx, "month"]), float(self.df.loc[idx, "sales_k"])

    def get_total_sales(self) -> float:
        """返回总销售额（单位：$k）。"""
        return float(self.df["sales_k"].sum())

    def get_avg_product_prices(self) -> List[Tuple[str, float]]:
        """返回每月单个产品的平均售价列表（单位：$）。"""
        return [
            (str(row["month"]), float(row["avg_product_price"]))
            for _, row in self.df.iterrows()
        ]

    def summary(self) -> Dict[str, object]:
        """汇总所有核心分析指标，方便程序调用或序列化。"""
        high_month, high_val = self.get_highest_sales()
        low_month, low_val = self.get_lowest_sales()
        return {
            "average_sales_k": self.get_average_sales(),
            "highest_sales": {"month": high_month, "sales_k": high_val},
            "lowest_sales": {"month": low_month, "sales_k": low_val},
            "total_sales_k": self.get_total_sales(),
            "avg_product_price_by_month": dict(self.get_avg_product_prices()),
        }

    def print_report(self) -> None:
        """格式化打印完整分析结果。"""
        avg_sales = self.get_average_sales()
        high_month, high_val = self.get_highest_sales()
        low_month, low_val = self.get_lowest_sales()
        total_sales = self.get_total_sales()

        print(f"Average sales ($k): {avg_sales}")
        print(f"Highest sales ($k): {high_val}")
        print(f"Highest-sales month: {high_month}")
        print("-" * 40)
        print(f"Lowest sales ($k): {low_val}")
        print(f"Lowest-sales month: {low_month}")
        print("-" * 40)
        print(f"Total sales for 6 months ($k): {total_sales}")
        print("-" * 40)
        print("Average sale price of a product for each month ($):")
        for month, price in self.get_avg_product_prices():
            print(f"{month}: ${price:.2f}")


if __name__ == "__main__":
    sales = pd.DataFrame({
        "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "sales_k": [80, 85, 20, 95, 51, 30],
        "sold_product": [32, 66, 121, 600, 20, 999],
    })

    analyzer = SalesAnalyzer(sales)
    analyzer.print_report()