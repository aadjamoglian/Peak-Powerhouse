import os
from dotenv import load_dotenv
import mysql.connector
from python_crud import PeakPowerhouseQueries
import pyfiglet

# Load username and password from .env file
load_dotenv()

def print_menu():
    print("\nMenu Options:")
    print("1. View Tables")
    print("2. Insert Sales Details")
    print("3. Update Sales Details")
    print("4. Delete Sales Details")
    print("5. Add Sale")
    print("6. Update Sale")
    print("7. Delete Sale")
    print("8. Other Saved Queries")
    print("9. BI Graphs")
    print("10. Reset DB")
    print("0. Exit")

def print_view_table_menu():
    tables = ['Locations', 'Members', 'Memberships', 'Employees', 'Roles', 'Sales', 'Sales Details', 'Products']
    for index, table in enumerate(tables, start=1):
        print(f"{index}. View {table} table")

def print_saved_queries():
    queries = ['Sales By Location']
    for index, query in enumerate(queries, start=1):
        print(f"{index}. View {query} table")

def print_graph_options():
    graphs = ['Sales By Location', 'Sales By Employee']
    for index, graph in enumerate(graphs, start=1):
        print(f"{index}. View {graph} graph")

def get_valid_id(prompt, valid_ids):
    while True:
        user_input = input(prompt).strip()

        if user_input == "0":
            print("Operation cancelled. Returning to main menu.")
            return None

        if user_input in valid_ids:
            return user_input

        print("Invalid ID. Please select an ID from the list above.")

# Validate quantity and allow users to cancel
def get_valid_quantity(prompt):
    while True:
        user_input = input(prompt).strip()

        if user_input == "0":
            print("Operation cancelled. Returning to main menu.")
            return None

        try:
            quantity = int(user_input)

            if quantity >= 1:
                return quantity

        except ValueError:
            pass

        print("Invalid quantity. Please enter a whole number of 1 or greater, or enter 0 to cancel.")


def main():
    conn = mysql.connector.connect(
        host = os.getenv('DB_HOST'),
        user = os.getenv('DB_USERNAME'),
        password = os.getenv('DB_PASSWORD'),
        database = 'peak_ph_db'
    )

    cursor = conn.cursor()

    q = PeakPowerhouseQueries(cursor, conn)

    ascii_art = pyfiglet.figlet_format("Peak Powerhouse Gym Database")
    print(ascii_art)

    while True:
        print_menu()
        choice = input("\nChoose an option: ")

        if choice == "1":
            print("\n Table Options:")
            print_view_table_menu()
            print("0. Exit")
            view_choice = input("\nChoose an option: ")
            
            if view_choice == "1":
                locations = q.get_all_locations()
                print()
                for location in locations:
                    print(location)

            elif view_choice == "2":
                members = q.get_all_members()
                print()
                for member in members:
                    print(member)

            elif view_choice == "3":
                memberships = q.get_all_memberships()
                print()
                for membership in memberships:
                    print(membership)
                
            elif view_choice == "4":
                employees = q.get_all_employees()
                print()
                for employee in employees:
                    print(employee)

            elif view_choice == "5":
                roles = q.get_all_roles()
                print()
                for role in roles:
                    print(role)

            elif view_choice == "6":
                sales = q.get_all_sales()
                print()
                for sale in sales:
                    print(sale)

            elif view_choice == "7":
                sales_details = q.get_all_sales_details()
                print()
                for sales_detail in sales_details:
                    print(sales_detail)

            elif view_choice == "8":
                products = q.get_all_products()
                print()
                for product in products:
                    print(product)
            
            elif view_choice == "0":
                pass
            
            else:
                print("Invalid option...")
                print("Returing to main menu.")

        elif choice == "2":
            sales = q.get_all_sales()
            print("\nTransaction IDs:")
            for sale in sales:
                print(sale[0])

            valid_ids = [str(sale[0]) for sale in sales]

            transaction_id = get_valid_id(
                "\nEnter transaction ID from the list above (0 to cancel): ",
                valid_ids
            )

            if transaction_id is None:
                continue

            # Display existing products in the selected sale
            sales_details = q.get_all_sales_details()
            print(f"\nCurrent products in Sale {transaction_id}:")
            for detail in sales_details:
                if str(detail[1]) == transaction_id:
                    print(f"{detail[2]} - {detail[4]} (Quantity: {detail[3]})")

            products = q.get_all_products()
            print("\nProducts: ")
            for product in products:
                print(f"{product[0]} - {product[1]} ({product[2]}), Price: {product[3]}, Cost: {product[4]}")

            valid_product_ids = [str(product[0]) for product in products]

            product_id = get_valid_id(
                "\nEnter product ID from the list above (0 to cancel): ",
                valid_product_ids
            )

            if product_id is None:
                continue

            quantity = get_valid_quantity(
                "\nEnter quantity for product to be added: "
            )
            if quantity is None:
                continue

            try:
                new_id = q.add_sales_detail(transaction_id, product_id, quantity)
                print(f"Sales detail added successfully. Sales Details ID: {new_id}")

                # Display updated products in the selected sale
                print(f"\nUpdated products in Sale {transaction_id}:")

                sales_details = q.get_all_sales_details()
                for detail in sales_details:
                    if str(detail[1]) == transaction_id:
                        if detail[0] == new_id:
                            print(f"{detail[2]} - {detail[4]} (Quantity: {detail[3]}) [NEW]")
                        else:
                            print(f"{detail[2]} - {detail[4]} (Quantity: {detail[3]})")

            except mysql.connector.Error as err:
                conn.rollback()

                if err.errno == 1062:
                    print("This product already exists in this sale.")
                    print("Please update the existing quantity instead.")
                else:
                    print(f"Unable to add sales detail: {err}")


        elif choice == "3":
            sales_details = q.get_all_sales_details()
            print("\nSales Details:")
            for detail in sales_details:
                print(f"ID: {detail[0]} | Sale: {detail[1]} | {detail[4]} | Qty: {detail[3]}")

            valid_detail_ids = [str(detail[0]) for detail in sales_details]
            update_id = get_valid_id(
                "\nEnter Sales Details ID from the list above (0 to cancel): ",
                valid_detail_ids
            )
            if update_id is None:
                continue

            # Display the selected product and its current quantity
            for detail in sales_details:
                if str(detail[0]) == update_id:
                    transaction_id = detail[1]
                    product_name = detail[4]
                    old_quantity = detail[3]
                    break
            else:
                print("Sales detail not found.")
                continue

            print(f"\nSelected product: {product_name}")
            print(f"Current quantity: {old_quantity}")

            quantity = get_valid_quantity("\nEnter new quantity: ")
            if quantity is None:
                continue

            if quantity == old_quantity:
                print("\nQuantity is unchanged. No update needed.")
                continue
            try:
                q.update_sales_detail_quantity(update_id, quantity)

            except mysql.connector.Error as err:
                conn.rollback()
                print(f"\nUnable to update sales detail: {err}")
                continue
            print("\nSales detail updated successfully.")
            print(f"Quantity changed from {old_quantity} to {quantity}.")

            # Display updated products in the selected sale
            print(f"\nUpdated products in Sale {transaction_id}:")

            sales_details = q.get_all_sales_details()

            for detail in sales_details:
                if detail[1] == transaction_id:
                    if str(detail[0]) == update_id:
                        print(f"{detail[2]} - {detail[4]} (Quantity: {detail[3]}) [UPDATED]")
                    else:
                        print(f"{detail[2]} - {detail[4]} (Quantity: {detail[3]})")


        elif choice == "4":
            sales_details = q.get_all_sales_details()
            print("\nSales Details:")

            for detail in sales_details:
                print(f"ID: {detail[0]} | Sale: {detail[1]} | {detail[4]} | Qty: {detail[3]}")

            # Validate sales details ID
            valid_detail_ids = [str(detail[0]) for detail in sales_details]

            delete_id = get_valid_id(
                "\nEnter Sales Details ID from the list above (0 to cancel): ",
                valid_detail_ids
            )

            if delete_id is None:
                continue

            # Display the selected sales detail
            for detail in sales_details:
                if str(detail[0]) == delete_id:
                    transaction_id = detail[1]
                    product_name = detail[4]
                    old_quantity = detail[3]
                    break
            else:
                print("Sales detail not found.")
                continue

            print(f"\nSelected product: {product_name}")
            print(f"Sale ID: {transaction_id}")
            print(f"Current quantity: {old_quantity}")

            # Confirm deletion
            while True:
                confirm = input(
                    "\nAre you sure you want to delete this sales detail? (y/n): "
                ).strip().lower()

                if confirm in ("y", "n"):
                    break

                print("Invalid input. Please enter y or n.")

            if confirm == "n":
                print("Operation cancelled. Returning to main menu.")
                continue
            try:
                q.delete_sales_detail(delete_id)

            except mysql.connector.Error as err:
                conn.rollback()
                print(f"\nUnable to delete sales detail: {err}")
                continue

            # Get updated sales details
            sales_details = q.get_all_sales_details()

            # Verify that the selected sales detail was deleted
            if any(str(detail[0]) == delete_id for detail in sales_details):
                print("\nSales detail was not deleted.")
                continue

            print("\nSales detail deleted successfully.")
            print(f"{product_name} (Quantity: {old_quantity}) [DELETED]")

            # Display remaining products in the selected sale
            print(f"\nUpdated products in Sale {transaction_id}:")

            remaining_products = [
                detail for detail in sales_details
                if detail[1] == transaction_id
            ]

            if remaining_products:
                for detail in remaining_products:
                    print(f"{detail[2]} - {detail[4]} (Quantity: {detail[3]})")
            else:
                print("No remaining products in this sale.")


        elif choice == "5":
            print()
            members = q.get_all_members()
            for member in members:
                print(f"Id: {member[0]}, Name: {member[1]} {member[2]}")
            member_id = input("Enter a member Id: ")

            print()
            employees = q.get_all_employees()
            for employee in employees:
                print(f"Id: {employee[0]}, Name: {employee[1]} {employee[2]}")
            employee_id = input("Enter an employee Id: ")

            print()
            locations = q.get_all_locations()
            for location in locations:
                print(f"Id: {location[0]}, Address: {location[1]}")
            location_id = input("Enter an location Id: ")

            new_id = q.add_sale(member_id, employee_id, location_id)

            if new_id is not None:
                print(f"Sale Id: {new_id} added")

        elif choice == "6":
            print()
            sales = q.get_all_sales()
            for sale in sales:
                print(f"Sale Id: {sale[0]}, Total: {sale[1]}, Member Id: {sale[2]}, Employee Id: {sale[3]}, Location Id: {sale[4]}")

            trans_id = input("\nEnter Sale Id for sale you want to update: ")

            print()
            members = q.get_all_members()
            for member in members:
                print(f"Id: {member[0]}, Name: {member[1]} {member[2]}")
            member_id = input("\nEnter a member Id: ")

            print()
            employees = q.get_all_employees()
            for employee in employees:
                print(f"Id: {employee[0]}, Name: {employee[1]} {employee[2]}")
            employee_id = input("\nEnter an employee Id: ")

            print()
            locations = q.get_all_locations()
            for location in locations:
                print(f"Id: {location[0]}, Address: {location[1]}")
            location_id = input("\nEnter an location Id: ")

            rowcount = q.update_sale(trans_id, member_id, employee_id, location_id)

            if rowcount is not None:
                print(f"{rowcount} row affected.")


        elif choice == "7":
            print()
            sales = q.get_all_sales()
            for sale in sales:
                print(f"Sale Id: {sale[0]}, Total: {sale[1]}, Member Id: {sale[2]}, Employee Id: {sale[3]}, Location Id: {sale[4]}")

            # Validate sale ID
            valid_sale_ids = [str(sale[0]) for sale in sales]

            sale_id = get_valid_id(
                "\nEnter Sale ID from the list above (0 to cancel): ",
                valid_sale_ids
            )

            if sale_id is None:
                continue

            sales_details = q.get_sales_details_for_sale(sale_id)
            sales_details_count = len(sales_details)

            print()
            print(f"There are {sales_details_count} sales details associated with this sale.")
            print()

            # Confirm deletion
            while True:
                confirm = input(
                    "Are you sure you want to delete this sale and its related sales details? (y/n): "
                ).strip().lower()

                if confirm == "y" or confirm == "n":
                    break
                else:
                    print("Invalid input. Please enter y or n.")

            if confirm == "n":
                print("Operation cancelled. Returning to main menu.")
                continue

            for sales_detail in sales_details:
                q.delete_sales_detail(sales_detail[0])

            q.delete_sale(sale_id)

            # Verify that the sale was deleted
            updated_sales = q.get_all_sales()
            sale_deleted = True

            for sale in updated_sales:
                if str(sale[0]) == sale_id:
                    sale_deleted = False
                    break

            if sale_deleted:
                print(f"\nSale {sale_id} deleted successfully.")
            else:
                print("\nSale was not deleted.")

        elif choice == "8":
            print("\nSaved Query Options")
            print_saved_queries()
            print("0. Exit")
            query_choice = input("\nChoose an option: ")

            if query_choice == "1":
                rows = q.get_sales_by_location()
                print()
                for row in rows:
                    print(row)

            elif query_choice == "0":
                print("Returning to main menu.")

            else:
                print("Invalid option...")

        elif choice == "9":
            print("\nGraph Options")
            print_graph_options()
            print("0. Exit")
            graph_choice = input("Choose an option: ")
            print()
            
            if graph_choice == "1":
                q.print_graph_sales_by_location()

            elif graph_choice == "2":
                q.print_graph_sales_by_employee()

            elif graph_choice == "0":
                print("Exiting graph options...")

            else:
                print("Invalid option, returning to main menu...")


        elif choice == "10":
            print("Reseting database now...")
            q.reset_database()
            
        
        elif choice == "0":
            print("Exiting program.")
            break

        else:
            print("Invalid option...")


if __name__ == "__main__":
    main()
