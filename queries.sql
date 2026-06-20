-- Verifica que todas las tablas fueron cargadas:
SELECT 'customers' tabla, COUNT(*) registros
FROM customers

UNION ALL

SELECT 'products', COUNT(*)
FROM products

UNION ALL

SELECT 'orders', COUNT(*)
FROM orders

UNION ALL

SELECT 'payments', COUNT(*)
FROM payments

UNION ALL

SELECT 'order_items', COUNT(*)
FROM order_items

UNION ALL

SELECT 'order_status_history', COUNT(*)
FROM order_status_history

UNION ALL

SELECT 'order_audit', COUNT(*)
FROM order_audit;

-- Busca clientes fantasma
SELECT COUNT(*)

FROM orders o

LEFT JOIN customers c
ON o.customer_id=c.customer_id

WHERE c.customer_id IS NULL;

-- Busca pagos sin orden
SELECT COUNT(*)

FROM payments p

LEFT JOIN orders o
ON p.order_id=o.order_id

WHERE o.order_id IS NULL;

-- Checkea si existen órdenes en negativo
SELECT COUNT(*)

FROM orders

WHERE order_total < 0;