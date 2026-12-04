
import pyodbc
import pytest

from python.db_connection import get_connection


@pytest.fixture(scope="module")
def db_connection():

    connection = get_connection()

    yield connection

    connection.close()


def run_count_query(connection, query):

    cursor = connection.cursor()

    cursor.execute(query)

    result = cursor.fetchone()[0]

    cursor.close()

    return result


def test_no_duplicate_customer_ids(db_connection):

    query = """
        SELECT COUNT(*)
        FROM (
            SELECT customer_id
            FROM staging.customers_raw
            GROUP BY customer_id
            HAVING COUNT(*) > 1
        ) duplicates
    """

    defects = run_count_query(db_connection, query)

    assert defects == 0, (
        f"Found {defects} duplicate customer IDs"
    )


def test_accounts_have_valid_customers(db_connection):

    query = """
        SELECT COUNT(*)
        FROM staging.accounts_raw a
        LEFT JOIN staging.customers_raw c
            ON a.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """

    defects = run_count_query(db_connection, query)

    assert defects == 0, (
        f"Found {defects} accounts without valid customers"
    )


def test_transactions_have_valid_accounts(db_connection):

    query = """
        SELECT COUNT(*)
        FROM staging.transactions_raw t
        LEFT JOIN staging.accounts_raw a
            ON t.account_id = a.account_id
        WHERE a.account_id IS NULL
    """

    defects = run_count_query(db_connection, query)

    assert defects == 0, (
        f"Found {defects} transactions without valid accounts"
    )


def test_transaction_customer_ownership(db_connection):

    query = """
        SELECT COUNT(*)
        FROM staging.transactions_raw t
        INNER JOIN staging.accounts_raw a
            ON t.account_id = a.account_id
        WHERE t.customer_id IS NULL
           OR a.customer_id IS NULL
           OR t.customer_id <> a.customer_id
    """

    defects = run_count_query(db_connection, query)

    assert defects == 0, (
        f"Found {defects} incorrect transaction ownership records"
    )


def test_no_duplicate_transaction_ids(db_connection):

    query = """
        SELECT COUNT(*)
        FROM (
            SELECT transaction_id
            FROM staging.transactions_raw
            GROUP BY transaction_id
            HAVING COUNT(*) > 1
        ) duplicates
    """

    defects = run_count_query(db_connection, query)

    assert defects == 0, (
        f"Found {defects} duplicate transaction IDs"
    )
