import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

OUTPUT_DIR = "reports"
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

def calculate_metrics(df: pd.DataFrame):
    """Calculate key metrics from the cleaned dataframe."""
    metrics = {}
    if df.empty:
        return metrics
        
    if 'amount' in df.columns:
        metrics['total_sales'] = df['amount'].sum()
        metrics['avg_sale'] = df['amount'].mean()
        
    if 'product' in df.columns:
        metrics['top_product'] = df.groupby('product')['amount'].sum().idxmax()
        
    return metrics

def generate_visualizations(df: pd.DataFrame):
    """Generate and save plots as PNG files."""
    paths = []
    if df.empty:
        return paths

    sns.set_theme(style="whitegrid")

    # 1. Monthly Sales Trend
    if 'date' in df.columns and 'amount' in df.columns:
        df['month'] = df['date'].dt.to_period('M').astype(str)
        monthly = df.groupby('month')['amount'].sum().reset_index()
        
        plt.figure(figsize=(10, 6))
        sns.lineplot(data=monthly, x='month', y='amount', marker='o')
        plt.title('Monthly Sales Trend')
        plt.xticks(rotation=45)
        plt.tight_layout()
        path = os.path.join(OUTPUT_DIR, "monthly_trend.png")
        plt.savefig(path)
        plt.close()
        paths.append(path)

    # 2. Top Products Bar Chart
    if 'product' in df.columns and 'amount' in df.columns:
        top_products = df.groupby('product')['amount'].sum().nlargest(10).reset_index()
        plt.figure(figsize=(10, 6))
        sns.barplot(data=top_products, x='amount', y='product', palette='viridis')
        plt.title('Top 10 Products by Sales')
        plt.tight_layout()
        path = os.path.join(OUTPUT_DIR, "top_products.png")
        plt.savefig(path)
        plt.close()
        paths.append(path)

    # 3. Sales by Category Pie Chart
    if 'category' in df.columns and 'amount' in df.columns:
        cat_sales = df.groupby('category')['amount'].sum().reset_index()
        plt.figure(figsize=(8, 8))
        plt.pie(cat_sales['amount'], labels=cat_sales['category'], autopct='%1.1f%%', startangle=140)
        plt.title('Sales Distribution by Category')
        plt.tight_layout()
        path = os.path.join(OUTPUT_DIR, "category_distribution.png")
        plt.savefig(path)
        plt.close()
        paths.append(path)

    return paths
