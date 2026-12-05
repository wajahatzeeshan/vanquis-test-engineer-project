
USE BankingTestDB;
GO

-- Clear previous test results before a fresh run
TRUNCATE TABLE audit.test_results;
GO

/* TEST 1: Duplicate customer IDs */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Duplicate Customer IDs',
    'Uniqueness',
    (SELECT COUNT(*) FROM staging.customers_raw),
    COALESCE((
        SELECT SUM(duplicate_count - 1)
        FROM (
            SELECT customer_id, COUNT(*) AS duplicate_count
            FROM staging.customers_raw
            GROUP BY customer_id
            HAVING COUNT(*) > 1
        ) d
    ), 0),
    CASE WHEN EXISTS (
        SELECT customer_id
        FROM staging.customers_raw
        GROUP BY customer_id
        HAVING COUNT(*) > 1
    )
    THEN 'FAIL' ELSE 'PASS' END,
    SYSDATETIME();


/* TEST 2: Missing customer IDs */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Missing Customer IDs',
    'Completeness',
    COUNT(*),
    COALESCE(SUM(CASE
        WHEN customer_id IS NULL OR LTRIM(RTRIM(customer_id)) = ''
        THEN 1 ELSE 0 END), 0),
    CASE WHEN COALESCE(SUM(CASE
        WHEN customer_id IS NULL OR LTRIM(RTRIM(customer_id)) = ''
        THEN 1 ELSE 0 END), 0) = 0
        THEN 'PASS' ELSE 'FAIL' END,
    SYSDATETIME()
FROM staging.customers_raw;


/* TEST 3: Accounts without valid customers */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Accounts Without Valid Customers',
    'Referential Integrity',
    COUNT(*),
    SUM(CASE WHEN c.customer_id IS NULL THEN 1 ELSE 0 END),
    CASE WHEN SUM(CASE WHEN c.customer_id IS NULL
                       THEN 1 ELSE 0 END) = 0
         THEN 'PASS' ELSE 'FAIL' END,
    SYSDATETIME()
FROM staging.accounts_raw a
LEFT JOIN staging.customers_raw c
    ON a.customer_id = c.customer_id;


/* TEST 4: Transactions without valid accounts */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Transactions Without Valid Accounts',
    'Referential Integrity',
    COUNT(*),
    SUM(CASE WHEN a.account_id IS NULL THEN 1 ELSE 0 END),
    CASE WHEN SUM(CASE WHEN a.account_id IS NULL
                       THEN 1 ELSE 0 END) = 0
         THEN 'PASS' ELSE 'FAIL' END,
    SYSDATETIME()
FROM staging.transactions_raw t
LEFT JOIN staging.accounts_raw a
    ON t.account_id = a.account_id;


/* TEST 5: Transaction customer ownership */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Incorrect Transaction Customer Ownership',
    'Referential Integrity',
    COUNT(*),
    SUM(CASE
        WHEN a.account_id IS NOT NULL
         AND t.customer_id <> a.customer_id
        THEN 1 ELSE 0 END),
    CASE WHEN SUM(CASE
        WHEN a.account_id IS NOT NULL
         AND t.customer_id <> a.customer_id
        THEN 1 ELSE 0 END) = 0
        THEN 'PASS' ELSE 'FAIL' END,
    SYSDATETIME()
FROM staging.transactions_raw t
LEFT JOIN staging.accounts_raw a
    ON t.account_id = a.account_id
    AND (
    t.customer_id IS NULL
    OR a.customer_id IS NULL
    OR t.customer_id <> a.customer_id
);


/* TEST 6: Cards without valid accounts */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Cards Without Valid Accounts',
    'Referential Integrity',
    COUNT(*),
    SUM(CASE WHEN a.account_id IS NULL THEN 1 ELSE 0 END),
    CASE WHEN SUM(CASE WHEN a.account_id IS NULL
                       THEN 1 ELSE 0 END) = 0
         THEN 'PASS' ELSE 'FAIL' END,
    SYSDATETIME()
FROM staging.cards_raw c
LEFT JOIN staging.accounts_raw a
    ON c.account_id = a.account_id;


/* TEST 7: Loans without valid accounts */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Loans Without Valid Accounts',
    'Referential Integrity',
    COUNT(*),
    SUM(CASE WHEN a.account_id IS NULL THEN 1 ELSE 0 END),
    CASE WHEN SUM(CASE WHEN a.account_id IS NULL
                       THEN 1 ELSE 0 END) = 0
         THEN 'PASS' ELSE 'FAIL' END,
    SYSDATETIME()
FROM staging.loans_raw l
LEFT JOIN staging.accounts_raw a
    ON l.account_id = a.account_id;


/* TEST 8: Duplicate transaction IDs */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Duplicate Transaction IDs',
    'Uniqueness',
    (SELECT COUNT(*) FROM staging.transactions_raw),
    COALESCE((
        SELECT SUM(duplicate_count - 1)
        FROM (
            SELECT transaction_id, COUNT(*) AS duplicate_count
            FROM staging.transactions_raw
            GROUP BY transaction_id
            HAVING COUNT(*) > 1
        ) d
    ), 0),
    CASE WHEN EXISTS (
        SELECT transaction_id
        FROM staging.transactions_raw
        GROUP BY transaction_id
        HAVING COUNT(*) > 1
    )
    THEN 'FAIL' ELSE 'PASS' END,
    SYSDATETIME();

/* TEST 9: Duplicate Account IDs */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Duplicate Account IDs',
    'Uniqueness',
    (SELECT COUNT(*) FROM staging.accounts_raw),

    COALESCE((
        SELECT SUM(duplicate_count - 1)
        FROM (
            SELECT account_id, COUNT(*) AS duplicate_count
            FROM staging.accounts_raw
            GROUP BY account_id
            HAVING COUNT(*) > 1
        ) d
    ), 0),

    CASE WHEN EXISTS (
        SELECT account_id
        FROM staging.accounts_raw
        GROUP BY account_id
        HAVING COUNT(*) > 1
    )
    THEN 'FAIL' ELSE 'PASS' END,

    SYSDATETIME();

/* TEST 10: Duplicate Card IDs */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Duplicate Card IDs',
    'Uniqueness',
    (SELECT COUNT(*) FROM staging.cards_raw),

    COALESCE((
        SELECT SUM(duplicate_count - 1)
        FROM (
            SELECT card_id, COUNT(*) AS duplicate_count
            FROM staging.cards_raw
            GROUP BY card_id
            HAVING COUNT(*) > 1
        ) d
    ), 0),

    CASE WHEN EXISTS (
        SELECT card_id
        FROM staging.cards_raw
        GROUP BY card_id
        HAVING COUNT(*) > 1
    )
    THEN 'FAIL' ELSE 'PASS' END,

    SYSDATETIME();

/* TEST 11: Duplicate Loan IDs */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Duplicate Loan IDs',
    'Uniqueness',
    (SELECT COUNT(*) FROM staging.loans_raw),

    COALESCE((
        SELECT SUM(duplicate_count - 1)
        FROM (
            SELECT loan_id, COUNT(*) AS duplicate_count
            FROM staging.loans_raw
            GROUP BY loan_id
            HAVING COUNT(*) > 1
        ) d
    ), 0),

    CASE WHEN EXISTS (
        SELECT loan_id
        FROM staging.loans_raw
        GROUP BY loan_id
        HAVING COUNT(*) > 1
    )
    THEN 'FAIL' ELSE 'PASS' END,

    SYSDATETIME();
/* TEST 12: Duplicate Subscription IDs */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Duplicate Subscription IDs',
    'Uniqueness',
    (SELECT COUNT(*) FROM staging.subscriptions_raw),

    COALESCE((
        SELECT SUM(duplicate_count - 1)
        FROM (
            SELECT subscription_id, COUNT(*) AS duplicate_count
            FROM staging.subscriptions_raw
            GROUP BY subscription_id
            HAVING COUNT(*) > 1
        ) d
    ), 0),

    CASE WHEN EXISTS (
        SELECT subscription_id
        FROM staging.subscriptions_raw
        GROUP BY subscription_id
        HAVING COUNT(*) > 1
    )
    THEN 'FAIL' ELSE 'PASS' END,

    SYSDATETIME();

/* TEST 13: Missing Transaction Amounts */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Missing Transaction Amounts',
    'Completeness',

    COUNT(*),

    COALESCE(SUM(CASE
        WHEN amount IS NULL THEN 1
        ELSE 0
    END), 0),

    CASE
        WHEN COALESCE(SUM(CASE
            WHEN amount IS NULL THEN 1
            ELSE 0
        END), 0) = 0
        THEN 'PASS'
        ELSE 'FAIL'
    END,

    SYSDATETIME()

FROM staging.transactions_raw;


/* TEST 14: Zero Transaction Amounts */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Zero Transaction Amounts',
    'Business Rules',

    COUNT(*),

    COALESCE(SUM(CASE
        WHEN amount = 0 THEN 1
        ELSE 0
    END), 0),

    CASE
        WHEN COALESCE(SUM(CASE
            WHEN amount = 0 THEN 1
            ELSE 0
        END), 0) = 0
        THEN 'PASS'
        ELSE 'FAIL'
    END,

    SYSDATETIME()

FROM staging.transactions_raw;

/* TEST 15: Missing Transaction Account IDs */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Missing Transaction Account IDs',
    'Completeness',

    COUNT(*),

    COALESCE(SUM(CASE
        WHEN account_id IS NULL
             OR LTRIM(RTRIM(account_id)) = ''
        THEN 1
        ELSE 0
    END), 0),

    CASE
        WHEN COALESCE(SUM(CASE
            WHEN account_id IS NULL
                 OR LTRIM(RTRIM(account_id)) = ''
            THEN 1
            ELSE 0
        END), 0) = 0
        THEN 'PASS'
        ELSE 'FAIL'
    END,

    SYSDATETIME()

FROM staging.transactions_raw;

/* TEST 16: Invalid Loan Values */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Invalid Loan Values',
    'Business Rules',

    COUNT(*),

    COALESCE(SUM(CASE
        WHEN principal <= 0
          OR outstanding_balance < 0
          OR annual_rate < 0
        THEN 1
        ELSE 0
    END), 0),

    CASE
        WHEN COALESCE(SUM(CASE
            WHEN principal <= 0
              OR outstanding_balance < 0
              OR annual_rate < 0
            THEN 1
            ELSE 0
        END), 0) = 0
        THEN 'PASS'
        ELSE 'FAIL'
    END,

    SYSDATETIME()

FROM staging.loans_raw;

/* TEST 17: Invalid Account Balances */

INSERT INTO audit.test_results
(
    test_name,
    test_category,
    records_checked,
    defects_found,
    test_status,
    execution_date
)
SELECT
    'Invalid Account Balances',
    'Business Rules',

    COUNT(*),

    COALESCE(SUM(CASE
        WHEN initial_balance < 0
          OR current_balance < -overdraft_limit
          OR overdraft_limit < 0
        THEN 1
        ELSE 0
    END), 0),

    CASE
        WHEN COALESCE(SUM(CASE
            WHEN initial_balance < 0
              OR current_balance < -overdraft_limit
              OR overdraft_limit < 0
            THEN 1
            ELSE 0
        END), 0) = 0
        THEN 'PASS'
        ELSE 'FAIL'
    END,

    SYSDATETIME()

FROM staging.accounts_raw;
GO