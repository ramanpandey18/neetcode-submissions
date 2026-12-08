SELECT product_id, 'store1' as store, store1 AS price
from products WHERE store1 IS NOT NULL
UNION ALL
SELECT product_id, 'store2' as store, store2 AS price
from products WHERE store2 IS NOT NULL
UNION ALL
SELECT product_id, 'store3' as store, store3 AS price
from products WHERE store3 IS NOT NULL;

-- SELECT product_id, 'store1' AS store, store1 AS price
-- FROM products
-- WHERE store1 IS NOT NULL

-- UNION ALL

-- SELECT product_id, 'store2' AS store, store2 AS price
-- FROM products
-- WHERE store2 IS NOT NULL

-- UNION ALL

-- SELECT product_id, 'store3' AS store, store3 AS price
-- FROM products
-- WHERE store3 IS NOT NULL;
