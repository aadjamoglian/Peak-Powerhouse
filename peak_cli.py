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
            print("\nTransactions Ids:")
            for sale in sales:
                print(sale[0])
            transaction_id = input("\nEnter transaction id to add sales details for: ")

            products = q.get_all_products()
            print("\nProducts: ")
            for product in products:
                print(f"{product[0]} - {product[1]} ({product[2]}), Price: {product[3]}, Cost: {product[4]}")
            product_id = input("\nEnter product id to add product to sales details: ")

            quantity = input("\nEnter quantity for product to be added: ")
            q.add_sales_detail(transaction_id, product_id, quantity)

        elif choice == "3":
            sales_details = q.get_all_sales_details()
            print()
            for sales_detail in sales_details:
                print(sales_detail)
            update_id = input("\nEnter Sales Details Id to update quantity for: ")
            quantity = input("\nEnter new quantity: ")
            q.update_sales_detail_quantity(update_id, quantity)

        elif choice == "4":
            sales_details = q.get_all_sales_details()
            print()
            for sales_detail in sales_details:
                print(sales_detail)
            delete_id = input("\nEnter Sales Detiails Id to delete: ")
            q.delete_sales_detail(delete_id)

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
            
            sale_id = input("Enter Sale Id for sale you want to delete: ")

            sales_details = q.get_sales_details_for_sale(sale_id)
            sales_details_count = len(sales_details)

            print()
            print(f"There are {sales_details_count} sales details associated with this sale.")
            print()
            confirm = input("Are you sure you want to delete this sale and relates sales details? (Y/N) ")

            if confirm == "Y":
                for sales_detail in sales_details:
                    q.delete_sales_detail(sales_detail[0])
                q.delete_sale(sale_id)
                

            elif confirm == "N":
                print("Returning to main menu...")

            else:
                print("Invalid option, returning to main menu...")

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
