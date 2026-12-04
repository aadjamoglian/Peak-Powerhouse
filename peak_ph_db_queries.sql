
/* Select query to get all locations */
SELECT * FROM locations;

/* Select query to get all members */
SELECT member_id, member_fname, member_lname
FROM members;

/* Select query to get all memberships */
SELECT * FROM memberships;

/* Select query to get all employees */
SELECT employee_id, employee_fname, employee_lname,
       employee_phone, employee_email
FROM employees;

/* Select query to get all roles */
SELECT * FROM roles;

/* Select query to get all products */
SELECT * FROM products;

/* Select query to get all sales */
SELECT * FROM sales;

/* Select query to get all sales details with product names */
SELECT sales_details_id, sales_transaction_id, products_product_id, quantity, product_name
FROM sales_details
JOIN products ON sales_details.products_product_id = products.product_id
ORDER BY sales_details_id;

/* Select query to get total sales by location */
SELECT location_id, location_address, SUM(sale_total)
FROM locations
LEFT JOIN sales ON locations.location_id = sales.locations_location_id
GROUP BY location_id;

/* Select query to get total sales by employee */
SELECT employee_id, employee_fname, employee_lname, SUM(sale_total)
FROM employees
INNER JOIN sales ON employees.employee_id = sales.employees_employee_id
GROUP BY employee_id;

/* Insert query to add a sales detail */
/* the %s are placeholders for values that will be passed in */
CALL sp_AddSalesDetails(%s, %s, %s, @new_id);
SELECT @new_id;

/* Update query to modify the quantity of a sales detail */
CALL sp_UpdateSalesDetailsQuantity(%s, %s);

/* Delete a sales detail using its ID */
CALL sp_DeleteSalesDetails(%s);

/* Reset the database to its original state */
CALL sp_ResetPeakPowerhouseDatabase();