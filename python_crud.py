""" CS340 Design Python Class Application
-- Name: Arthur Adjamoglian & Min Deng
-- Citation for the following code: Starter code provided from Pyton CRUD Query App Assignment.
-- No AI was used in completion of this assignment. All work is original.

"""

import mysql.connector
import plotext as plt
import math

class PeakPowerhouseQueries(object):
    """Python app that queries various relationships in peak_ph_db"""

    def __init__(self, cursor, connection=None):
        self.cursor = cursor
        self.connection = connection

    def _commit(self):
        """Commit if a connection object was provided."""
        if self.connection is not None:
            self.connection.commit()

    def get_all_locations(self):
        """Get all locations from peak powerhouse gym"""
        
        sql = """
        select * from locations;
        """

        self.cursor.execute(sql)
        results = self.cursor.fetchall()
        return results

    def get_all_members(self):
        """Get all members across gyms member id, first name and last name"""

        sql = """
        select member_id, member_fname, member_lname from members;
        """

        self.cursor.execute(sql)
        results = self.cursor.fetchall()
        return results

    def get_all_memberships(self):
        """Get all memberships"""

        sql = """
        select * from memberships;
        """

        self.cursor.execute(sql)
        results = self.cursor.fetchall()
        return results

    def get_all_employees(self):
        """Get all employees employee id, first name, last name, phone, email"""

        sql = """
        select employee_id, employee_fname, employee_lname, employee_phone, employee_email
        from employees;
        """

        self.cursor.execute(sql)
        results = self.cursor.fetchall()
        return results

    def get_all_roles(self):
        """Get all roles"""

        sql = """
        select * from roles;
        """

        self.cursor.execute(sql)
        results = self.cursor.fetchall()
        return results

    def get_all_sales(self):
        """Get all sales records"""

        sql = """
        select * from sales;
        """

        self.cursor.execute(sql)
        results = self.cursor.fetchall()
        return results

    def get_all_sales_details(self):
        """Get all sales details records with product names"""

        sql = """
        SELECT sales_details_id, sales_transaction_id, products_product_id, quantity, product_name
        FROM sales_details
        JOIN products ON sales_details.products_product_id = products.product_id
        ORDER BY sales_details_id;
        """

        self.cursor.execute(sql)
        results = self.cursor.fetchall()
        return results

    def get_all_products(self):
        """Get all products"""

        sql = """
        select * from products;
        """

        self.cursor.execute(sql)
        results = self.cursor.fetchall()
        return results

    def get_sales_by_location(self):
        """Get sales by location"""

        sql = """
        select location_id, location_address, SUM(sale_total)
        from locations
        left join sales on locations.location_id = sales.locations_location_id
        group by location_id
        """
        self.cursor.execute(sql)
        results = self.cursor.fetchall()
        return results

    def get_sales_by_employee(self):
        """Get sales by employee"""

        sql = """
        select employee_id, employee_fname, employee_lname, SUM(sale_total)
        from employees
        inner join sales
        on employees.employee_id = sales.employees_employee_id
        group by employee_id
        """
        self.cursor.execute(sql)
        results = self.cursor.fetchall()
        return results

    def get_sales_details_for_sale(self, transaction_id):
        """Get sales details for specific sale"""
        sql = "CALL sp_GetSalesDetailsBySale(%s)"
        self.cursor.execute(sql, (transaction_id,))
        results = self.cursor.fetchall()

        # Clear any remaining result sets
        while self.cursor.nextset():
            pass

        return results

    def add_sales_detail(self, transaction_id, product_id, quantity):
        """Add a product to a sale and return the new sales_details_id."""
        sql = "CALL sp_AddSalesDetails(%s, %s, %s, @new_id)"
        self.cursor.execute(sql, (transaction_id, product_id, quantity))
        # Drain pending result sets
        while self.cursor.nextset():
            pass
        self.cursor.execute("SELECT @new_id")
        new_id = self.cursor.fetchone()[0]

        self._commit()
        return new_id

    def update_sales_detail_quantity(self, details_id, new_quantity):
        """Update the quantity of a sales detail."""
        sql = "CALL sp_UpdateSalesDetailsQuantity(%s, %s)"
        self.cursor.execute(sql, (details_id, new_quantity))
        self._commit()
        return self.cursor.rowcount

    def delete_sales_detail(self, details_id):
        """Delete a sales detail by its ID."""
        sql = "CALL sp_DeleteSalesDetails(%s)"
        self.cursor.execute(sql, (details_id,))
        self._commit()
        return self.cursor.rowcount

    def add_sale(self, member_id, employee_id, location_id):
        """Add a sale"""
        sql = "CALL sp_AddSale(%s, %s, %s, @new_id)"
        self.cursor.execute(sql, (member_id, employee_id, location_id))
        while self.cursor.nextset():
            pass
        self.cursor.execute("SELECT @new_id")
        new_id = self.cursor.fetchone()[0]

        self._commit()
        return new_id

    def update_sale(self, trans_id, member_id, employee_id, location_id):
        """Update a sale"""
        sql = "CALL sp_UpdateSale(%s, %s, %s, %s)"
        self.cursor.execute(sql, (trans_id, member_id, employee_id, location_id))
        self._commit()
        return self.cursor.rowcount

    def delete_sale(self, trans_id):
        """Delete sale"""
        sql = "CALL sp_DeleteSale(%s)"
        self.cursor.execute(sql, (trans_id,))
        self._commit()
        return self.cursor.rowcount

    def reset_database(self):
        """Reset the database to its original state."""
        self.cursor.execute("CALL sp_ResetPeakPowerhouseDatabase()")

        # Clear any remaining result sets
        while self.cursor.nextset():
            pass

        self._commit()
        return True

    def print_graph_sales_by_location(self):
        """Print Sales By Location graph"""
        plt.clear_figure()
        plt.plotsize(100, 18)

        locations = self.get_sales_by_location()
        locations_streets = []
        sales = []
        for location in locations:
            location_street = location[1].split(",")[0]
            locations_streets.append(location_street)

            sale = location[2]
            if sale is None:
                sales.append(0)
            else:
                sales.append(float(sale))

        plt.title("Sales By Location")
        plt.xlabel("Locations")
        plt.ylabel("Sales")

        plt.bar(
            locations_streets,
            sales
        )
        plt.show()

    def print_graph_sales_by_employee(self):
        """Print Sales By Employee graph"""
        plt.clear_figure()
        plt.plotsize(100, 14)

        employees = self.get_sales_by_employee()
        employee_names = []
        sales = []
        for employee in employees:
            employee_fullName = employee[1] + " " + employee[2]
            employee_names.append(employee_fullName)

            sale = employee[3]
            if sale is None:
                sales.append(0)
            else:
                sales.append(float(sale))

        plt.title("Sales By Employee")
        plt.xlabel("Employees")
        plt.ylabel("Sales")

        plt.bar(
            employee_names,
            sales
        )
        plt.show()
