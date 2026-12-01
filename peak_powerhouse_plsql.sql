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

DELIMITER ;

