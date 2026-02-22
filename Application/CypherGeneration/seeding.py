from neo4j import GraphDatabase
from dotenv import load_dotenv
import os

load_dotenv()

driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(os.getenv("NEO4J_USERNAME"), os.getenv("NEO4J_PASSWORD"))
)

def seed_data():
    with driver.session() as session:

        # Clear everything
        session.run("MATCH (n) DETACH DELETE n")
        print("Cleared existing data.")

        # Schema is now:
        # (Company)-[:REPORTED_REVENUE {year, revenue, total_net_sales, annual_revenue, end_date}]->()
        # No FiscalYear nodes — all revenue data lives on the relationship

        session.run("""
            MERGE (c:Company {name: "Apple Inc.", ticker: "AAPL"})

            MERGE (dummy:RevenueRecord {id: "AAPL_2023"})
            MERGE (c)-[:REPORTED_REVENUE {year: 2023, end_date: "2023-09-30", revenue: 383.3, annual_revenue: 383.3, total_net_sales: 383.3}]->(dummy)

            MERGE (dummy2:RevenueRecord {id: "AAPL_2022"})
            MERGE (c)-[:REPORTED_REVENUE {year: 2022, end_date: "2022-09-24", revenue: 394.3, annual_revenue: 394.3, total_net_sales: 394.3}]->(dummy2)

            MERGE (dummy3:RevenueRecord {id: "AAPL_2021"})
            MERGE (c)-[:REPORTED_REVENUE {year: 2021, end_date: "2021-09-25", revenue: 365.8, annual_revenue: 365.8, total_net_sales: 365.8}]->(dummy3)
        """)
        print("Seeded Apple Inc.")

        session.run("""
            MERGE (c:Company {name: "Microsoft Corporation", ticker: "MSFT"})

            MERGE (dummy:RevenueRecord {id: "MSFT_2023"})
            MERGE (c)-[:REPORTED_REVENUE {year: 2023, end_date: "2023-06-30", revenue: 211.9, annual_revenue: 211.9, total_net_sales: 211.9}]->(dummy)

            MERGE (dummy2:RevenueRecord {id: "MSFT_2022"})
            MERGE (c)-[:REPORTED_REVENUE {year: 2022, end_date: "2022-06-30", revenue: 198.3, annual_revenue: 198.3, total_net_sales: 198.3}]->(dummy2)

            MERGE (dummy3:RevenueRecord {id: "MSFT_2021"})
            MERGE (c)-[:REPORTED_REVENUE {year: 2021, end_date: "2021-06-30", revenue: 168.1, annual_revenue: 168.1, total_net_sales: 168.1}]->(dummy3)
        """)
        print("Seeded Microsoft Corporation.")

        session.run("""
            MERGE (c:Company {name: "Alphabet Inc.", ticker: "GOOGL"})

            MERGE (dummy:RevenueRecord {id: "GOOGL_2023"})
            MERGE (c)-[:REPORTED_REVENUE {year: 2023, end_date: "2023-12-31", revenue: 307.4, annual_revenue: 307.4, total_net_sales: 307.4}]->(dummy)

            MERGE (dummy2:RevenueRecord {id: "GOOGL_2022"})
            MERGE (c)-[:REPORTED_REVENUE {year: 2022, end_date: "2022-12-31", revenue: 282.8, annual_revenue: 282.8, total_net_sales: 282.8}]->(dummy2)
        """)
        print("Seeded Alphabet Inc.")

        # Verify
        result = session.run("""
            MATCH (c:Company)-[r:REPORTED_REVENUE]->()
            RETURN c.name AS company, r.year AS year, r.revenue AS revenue
            ORDER BY c.name, r.year
        """)
        print("\nSeeded Revenue Data:")
        for record in result:
            print(f"  {record['company']} | FY{record['year']} | ${record['revenue']}B")

if __name__ == "__main__":
    seed_data()
    driver.close()
    print("\nDone.")