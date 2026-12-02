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
        """Get all sales details records"""

        sql = """
        select * from sales_details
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

    def reset_database(self):
        """Reset the database to its original state."""
        self.cursor.execute("CALL sp_ResetPeakPowerhouseDatabase()")

        # Clear any remaining result sets
        while self.cursor.nextset():
            pass

        self._commit()
        return True

    def print_graph(self):
        """Print test graph"""
        plt.title("Graph Title")
        plt.xlabel("X Label")
        plt.ylabel("Y Label")
        plt.bar(
            ["Python", "C++", "Rust", "Go"],
            [85, 70, 60, 45]
        )
        plt.show()
