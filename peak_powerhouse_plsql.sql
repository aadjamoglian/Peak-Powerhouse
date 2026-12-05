USE peak_ph_db;
DELIMITER //

############################################
## ADD SALES DETAILS
############################################
DROP PROCEDURE IF EXISTS sp_AddSalesDetails//

CREATE PROCEDURE sp_AddSalesDetails(
    IN sales_trans_id INT,
    IN sales_prod_id INT,
    IN quant INT,
    OUT sales_details_id INT
)
BEGIN
    INSERT INTO `peak_ph_db`.`sales_details` (sales_transaction_id, products_product_id, quantity)
    VALUES(sales_trans_id, sales_prod_id, quant);

    SELECT LAST_INSERT_ID() INTO sales_details_id;
END //

############################################
## UPDATE SALES DETAILS
############################################
DROP PROCEDURE IF EXISTS sp_UpdateSalesDetailsQuantity//
CREATE PROCEDURE sp_UpdateSalesDetailsQuantity(
    IN details_id INT,
    IN new_quantity INT
)
BEGIN
    UPDATE sales_details
    SET quantity = new_quantity
    where sales_details_id = details_id;
END //

##########################################
## UPDATE SALES DETAILS PRODUCT
##########################################
DROP PROCEDURE IF EXISTS sp_UpdateSalesDetailsProduct//
CREATE PROCEDURE sp_UpdateSalesDetailsProduct(
    IN details_id INT,
    IN new_product_id INT
)
BEGIN
    UPDATE sales_details
    SET products_product_id = new_product_id
    WHERE sales_details_id = details_id;
END //

############################################
## DELETE SALES DETAILS
############################################
DROP PROCEDURE IF EXISTS sp_DeleteSalesDetails//
CREATE PROCEDURE sp_DeleteSalesDetails(
    IN details_id INT
)
BEGIN
    DELETE FROM sales_details
    WHERE sales_details_id = details_id;
END //

############################################
## GET SALES DETAILS BY TRANSACTION ID
############################################
DROP PROCEDURE IF EXISTS sp_GetSalesDetailsBySale//

CREATE PROCEDURE sp_GetSalesDetailsBySale(
    IN trans_id INT
)
BEGIN
    SELECT sales_details_id, quantity, sales_transaction_id, products_product_id
    FROM sales_details
    WHERE sales_transaction_id = trans_id;
END //

############################################
## ADD SALE
############################################
DROP PROCEDURE IF EXISTS sp_AddSale//
CREATE PROCEDURE sp_AddSale(
    IN member_id INT,
    IN employee_id INT,
    IN location_id INT,
    OUT transaction_id INT
)
BEGIN
    INSERT INTO `peak_ph_db`.`sales`(members_member_id, employees_employee_id, locations_location_id)
    VALUES(member_id, employee_id, location_id);

    SELECT LAST_INSERT_ID() INTO transaction_id;
END //


############################################
## UPDATE SALE
############################################
DROP PROCEDURE IF EXISTS sp_UpdateSale//
CREATE PROCEDURE sp_UpdateSale(
    IN trans_id INT,
    IN member_id INT,
    IN employee_id INT,
    IN location_id INT
)
BEGIN
    UPDATE sales
    SET members_member_id = member_id,
    employees_employee_id = employee_id,
    locations_location_id = location_id
    WHERE transaction_id = trans_id;
END //

############################################
## DELETE SALE
############################################
DROP PROCEDURE IF EXISTS sp_DeleteSale//
CREATE PROCEDURE sp_DeleteSale(
    IN trans_id INT
)
BEGIN
    DELETE FROM sales
    WHERE transaction_id = trans_id;
END //

############################################
## TRIGGER ON INSERT INTO SALES DETAILS
############################################
DROP TRIGGER IF EXISTS trg_sales_details_insert//
CREATE TRIGGER trg_sales_details_insert
AFTER INSERT ON `peak_ph_db`.`sales_details`
FOR EACH ROW
BEGIN
    UPDATE `peak_ph_db`.`sales` AS s
    SET s.sale_total = (
            SELECT IFNULL(
                SUM(p.product_price * sd.quantity * 1.1025), 
                0
            )
            FROM `peak_ph_db`.`sales_details` sd
            JOIN `peak_ph_db`.`products` p 
            ON sd.products_product_id = p.product_id
            WHERE sd.sales_transaction_id = NEW.sales_transaction_id
    )
    WHERE s.transaction_id = NEW.sales_transaction_id;

END //

############################################
## TRIGGER ON UPDATE IN SALES DETAILS
############################################
DROP TRIGGER IF EXISTS trg_sales_details_update//
CREATE TRIGGER trg_sales_details_update
AFTER UPDATE ON `peak_ph_db`.`sales_details`
FOR EACH ROW
BEGIN
    UPDATE `peak_ph_db`.`sales` AS s
    SET s.sale_total = (
            SELECT IFNULL(
                SUM(p.product_price * sd.quantity * 1.1025), 
                0
            )
            FROM `peak_ph_db`.`sales_details` sd
            JOIN `peak_ph_db`.`products` p 
            ON sd.products_product_id = p.product_id
            WHERE sd.sales_transaction_id = NEW.sales_transaction_id
    )
    WHERE s.transaction_id = NEW.sales_transaction_id;

END //

############################################
## TRIGGER ON DELETE IN SALES DETAILS
############################################
DROP TRIGGER IF EXISTS trg_sales_details_delete//
CREATE TRIGGER trg_sales_details_delete
AFTER DELETE ON `peak_ph_db`.`sales_details`
FOR EACH ROW
BEGIN
    UPDATE `peak_ph_db`.`sales` AS s
    SET s.sale_total = (
            SELECT IFNULL(
                SUM(p.product_price * sd.quantity * 1.1025), 
                0
            )
            FROM `peak_ph_db`.`sales_details` sd
            JOIN `peak_ph_db`.`products` p 
            ON sd.products_product_id = p.product_id
            WHERE sd.sales_transaction_id = OLD.sales_transaction_id
    )
    WHERE s.transaction_id = OLD.sales_transaction_id;

    -- Delete sale if total is zero
    DELETE FROM `peak_ph_db`.`sales`
    WHERE transaction_id = OLD.sales_transaction_id
    AND sale_total = 0;

END //

DELIMITER ;

