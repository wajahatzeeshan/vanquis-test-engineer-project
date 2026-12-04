
from python.db_connection import get_connection


def get_defect_count(query):

    connection = get_connection()

    try:
        cursor = connection.cursor()
        cursor.execute(query)

        result = cursor.fetchone()[0]

        cursor.close()

        return result

    finally:
        connection.close()


def test_detect_duplicate_customer_ids():

    query = """
        SELECT COUNT(*)
        FROM (
            SELECT customer_id
            FROM sandbox.customers_test
            GROUP BY customer_id
            HAVING COUNT(*) > 1
        ) d
    """

    defects = get_defect_count(query)

    assert defects > 0, (
        "Expected duplicate customer IDs "
        "but none were detected"
    )


def test_detect_invalid_customer_references():

    query = """
        SELECT COUNT(*)
        FROM sandbox.accounts_test a
        LEFT JOIN sandbox.customers_test c
            ON a.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """

    defects = get_defect_count(query)

    assert defects > 0, (
        "Expected invalid customer references"
    )


def test_detect_invalid_account_references():

    query = """
        SELECT COUNT(*)
        FROM sandbox.transactions_test t
        LEFT JOIN sandbox.accounts_test a
            ON t.account_id = a.account_id
        WHERE a.account_id IS NULL
    """

    defects = get_defect_count(query)

    assert defects > 0, (
        "Expected invalid account references"
    )


def test_detect_incorrect_customer_ownership():

    query = """
        SELECT COUNT(*)
        FROM sandbox.transactions_test t
        INNER JOIN sandbox.accounts_test a
            ON t.account_id = a.account_id
        WHERE t.customer_id <> a.customer_id
    """

    defects = get_defect_count(query)

    assert defects > 0, (
        "Expected incorrect customer ownership"
    )
