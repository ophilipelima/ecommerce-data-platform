from pathlib import Path
import pandas as pd

DATA_PATH = Path("data/raw")

chaves_compostas = {
    "data/raw/olist_order_items_dataset.csv": ["order_id", "order_item_id"],
    "data/raw/olist_order_payments_dataset.csv": ["order_id", "payment_sequential"]
}

# UNICIDADE

print("--------------------------")
print("    VERIFICAR UNICIDADE   ")
print("--------------------------")

for file in DATA_PATH.glob("*.csv"):

    file_key = file.as_posix() 
    df = pd.read_csv(file)

    print(f"\nTabela: {file_key}")

    if file_key in chaves_compostas:
        cols = chaves_compostas[file_key]
        is_unique = not df.duplicated(subset=cols).any()
        print(f"{cols}: {is_unique}")

    else:
        first_col = df.columns[0]
        print(f"{first_col}: {df[first_col].is_unique}")

# INTEGRIDADE REFERENCIAL

print("--------------------------")
print("  INTEGRIDADE REFERENCIAL ")
print("--------------------------")

customers_df = pd.read_csv("data/raw/olist_customers_dataset.csv")
orders_df = pd.read_csv("data/raw/olist_orders_dataset.csv")
order_items_df = pd.read_csv("data/raw/olist_order_items_dataset.csv")
products_df = pd.read_csv("data/raw/olist_products_dataset.csv")
sallers_df = pd.read_csv("data/raw/olist_sellers_dataset.csv")
payments_df = pd.read_csv("data/raw/olist_order_payments_dataset.csv")

print("\nIntegridade Pedidos -> Cliente:")
print(orders_df["customer_id"].isin(customers_df["customer_id"]).all())

print("\nIntegridade Itens de pedidos -> Produtos:")
print(order_items_df["product_id"].isin(products_df["product_id"]).all())

print("\nIntegridade Vendedor(em items) -> Vendedores ")
print(order_items_df["seller_id"].isin(sallers_df["seller_id"]).all())

print("\nIntegridade Pedido -> Itens de pedido")
print(orders_df["order_id"].isin(order_items_df["order_id"]).all())

orders_without_items = orders_df[~orders_df["order_id"].isin(order_items_df["order_id"])]
print("\n",orders_without_items["order_status"].value_counts())

# GRANULARIDADE
print("\n--------------------------")
print("       GRANULARIDADE      ")
print("--------------------------")

# Quantos itens existem, em média, por pedido?
qtdPedidos = len(order_items_df.groupby("order_id").size()) #buscando na tabela de itens, visto que na tabela de pedidos existem pedidos que não foram concluidos
qtdItens = order_items_df.groupby("order_id").size().sum()
mediaItens = qtdItens / qtdPedidos
print(f"\nMedia de itens por pedido: {mediaItens}")

# Quantos pagamentos existem, em média, por pedido?
qtdPagamentos  = payments_df["order_id"].value_counts().sum()
mediaPagamentos = qtdPagamentos / qtdPedidos
print(f"\nMedia de pagamentos por pedido: {mediaPagamentos}")

# Quantidade de itens por pedido
itens_por_pedido = (order_items_df.groupby("order_id").size())
print("\nDistribuição de itens por pedido:")
print(itens_por_pedido.describe())
print("Pedidos com mais de um item:",(itens_por_pedido > 1).sum())
print("Máximo de itens em um pedido:",itens_por_pedido.max())

pagamentos_por_pedido = (payments_df.groupby("order_id").size())
print("\nDistribuição de pagamentos por pedido:")
print(pagamentos_por_pedido.describe())
print("Pedidos com mais de um pagamento:",(pagamentos_por_pedido > 1).sum())
print("Máximo de pagamentos em um pedido:",pagamentos_por_pedido.max())
