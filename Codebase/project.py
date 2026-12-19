import pandas as pd

FILE_NAME = "workload.csv"import tkinter as tk
from tkinter import messagebox
import pandas as pd

FILE_NAME = "workload.csv"
WEEKLY_LIMIT = 16


def load_data():
    try:
        return pd.read_csv(FILE_NAME)
    except FileNotFoundError:
        messagebox.showerror("Error", f"'{FILE_NAME}' not found in this folder.")
        return None


def get_totals(df):
    return df.groupby("Faculty", sort=False)["Hours"].sum().to_dict()


def show_summary():
    output.delete("1.0", tk.END)
    for fac, hrs in get_totals(df).items():
        if hrs > WEEKLY_LIMIT:
            output.insert(tk.END, f"{fac} : {hrs} hours - OVERLOADED by {hrs - WEEKLY_LIMIT} hours\n")
        else:
            output.insert(tk.END, f"{fac} : {hrs} hours ({WEEKLY_LIMIT - hrs} free)\n")


def assign_subject():
    global df
    fac = faculty_entry.get().strip()
    sub = subject_entry.get().strip()
    try:
        hrs = int(hours_entry.get().strip())
        if hrs <= 0:
            raise ValueError
    except ValueError:
        messagebox.showwarning("Invalid Input", "Hours must be a positive whole number.")
        return

    new_total = get_totals(df).get(fac, 0) + hrs
    if new_total > WEEKLY_LIMIT:
        messagebox.showwarning("Limit Exceeded", f"Cannot assign: {fac} would have {new_total} hours, exceeding the {WEEKLY_LIMIT}-hour limit.")
        return

    new_row = pd.DataFrame([{"Faculty": fac, "Subject": sub, "Hours": hrs}])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)

    status = "limit reached" if new_total == WEEKLY_LIMIT else f"{WEEKLY_LIMIT - new_total} free"
    messagebox.showinfo("Success", f"Assigned. {fac} now has {new_total} hours ({status}).")
    show_summary()


def find_faculty():
    try:
        needed = int(hours_entry.get().strip())
        if needed <= 0:
            raise ValueError
    except ValueError:
        messagebox.showwarning("Invalid Input", "Enter a positive whole number in Hours.")
        return

    output.delete("1.0", tk.END)
    output.insert(tk.END, f"Faculty available for {needed} hours:\n")
    found = False
    for fac, hrs in get_totals(df).items():
        free = WEEKLY_LIMIT - hrs
        if free >= needed:
            output.insert(tk.END, f"{fac} : {free} hours free\n")
            found = True
    if not found:
        output.insert(tk.END, "None available.\n")


# --- UI Setup ---
root = tk.Tk()
root.title("Faculty Workload Management System")
root.geometry("460x360")

df = load_data()
if df is None:
    root.destroy()
    exit()

# Inputs
tk.Label(root, text="Faculty:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
faculty_entry = tk.Entry(root, width=28)
faculty_entry.grid(row=0, column=1, columnspan=2, pady=5)

tk.Label(root, text="Subject:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
subject_entry = tk.Entry(root, width=28)
subject_entry.grid(row=1, column=1, columnspan=2, pady=5)

tk.Label(root, text="Hours (Assign / Search):").grid(row=2, column=0, padx=10, pady=5, sticky="e")
hours_entry = tk.Entry(root, width=28)
hours_entry.grid(row=2, column=1, columnspan=2, pady=5)

# Buttons
tk.Button(root, text="Show Summary", command=show_summary).grid(row=3, column=0, pady=10)
tk.Button(root, text="Assign Subject", command=assign_subject).grid(row=3, column=1, pady=10)
tk.Button(root, text="Find Available", command=find_faculty).grid(row=3, column=2, pady=10)

# Output Box
output = tk.Text(root, height=10, width=52)
output.grid(row=4, column=0, columnspan=3, padx=10, pady=5)

show_summary()
root.mainloop()

WEEKLY_LIMIT = 16


def load_workload():
    #reads workload.csv using pandas and handles a missing file
    try:
        df = pd.read_csv(FILE_NAME)
        return df
    except FileNotFoundError:
        print(f"Error: '{FILE_NAME}' was not found in the current folder.")
        print("Please make sure workload.csv exists before running the program.")
        return None


def get_faculty_hours(df):
    #groups the data by faculty and returns a dictionary
    #using sort=False keeps the faculty in the order they appear in your csv file
    return df.groupby("Faculty", sort=False)["Hours"].sum().to_dict()


def show_workload_summary(df):
    #testcase1- displays total hours,free hours ,or overload status for each faculty
    totals = get_faculty_hours(df)
    for faculty, total_hours in totals.items():
        if total_hours > WEEKLY_LIMIT:
            overloaded_by = total_hours - WEEKLY_LIMIT
            print(f"{faculty} : {total_hours} hours - OVERLOADED by {overloaded_by} hours")
        else:
            free_hours = WEEKLY_LIMIT - total_hours
            print(f"{faculty} : {total_hours} hours ({free_hours} free)")


def assign_subject(df):
    #testcase 2and3- assign a new subject after validating hours and the 16hours limit
    faculty = input("Faculty: ").strip()
    subject = input("Subject: ").strip()
    hours_input = input("Hours: ").strip()

    # testcase- hours is a positive wholenumber
    try:
        hours = int(hours_input)
        if hours <= 0:
            print("Hours must be a positive whole number.")
            return df
    except ValueError:
        print("Hours must be a positive whole number.")
        return df

    totals = get_faculty_hours(df)
    current_hours = totals.get(faculty, 0)
    new_total = current_hours + hours

    #testcase- assignment does not exceed the 16hours limit
    if new_total > WEEKLY_LIMIT:
        print(f"Cannot assign: {faculty} would have {new_total} hours, exceeding the {WEEKLY_LIMIT}-hour limit.")
        return df

    # add the new subject to dataframe and save back to workload.csv
    new_row = pd.DataFrame([{"Faculty": faculty, "Subject": subject, "Hours": hours}])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)

    #testcase2- display confirmation message
    if new_total == WEEKLY_LIMIT:
        print(f"Assigned. {faculty} now has {new_total} hours (limit reached).")
    else:
        free_left = WEEKLY_LIMIT - new_total
        print(f"Assigned. {faculty} now has {new_total} hours ({free_left} free).")

    return df


def find_faculty_with_free_hours(df):
    #testcase4- find all faculty members with at least requested free hours
    hours_input = input("Hours needed: ").strip()
    try:
        hours_needed = int(hours_input)
        if hours_needed <= 0:
            print("Hours needed must be a positive whole number.")
            return
    except ValueError:
        print("Hours needed must be a positive whole number.")
        return

    totals = get_faculty_hours(df)
    print(f"Faculty available for {hours_needed} hours:")
    found = False

    for faculty, total_hours in totals.items():
        free_hours = WEEKLY_LIMIT - total_hours
        if free_hours >= hours_needed:
            print(f"{faculty} : {free_hours} hours free")
            found = True

    if not found:
        print("No faculty available with enough free hours.")


def main():
    df = load_workload()
    if df is None:
        return  # Exit cleanly if workload.csv is missing

    while True:
        print("\n--- Faculty Workload Management System ---")
        print("1. Show workload summary")
        print("2. Assign subject")
        print("3. Find faculty with free hours")
        print("4. Exit")

        choice = input("Menu: ").strip()

        if choice == "1":
            show_workload_summary(df)
        elif choice == "2":
            df = assign_subject(df)
        elif choice == "3":
            find_faculty_with_free_hours(df)
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
