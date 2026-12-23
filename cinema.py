import tkinter as tk

# Create the main application window.
root = tk.Tk()
root.title("Cinema Reservation")
root.geometry("500x550")

# Set the number of seat rows and columns.
rows = 5
cols = 6

# Store each seat's reservation status.
# False means available, and True means reserved.
seats = {}

# Store the seat buttons so their colors can be updated.
buttons = {}

# Display the total number of reserved and available seats.
tk.Label(
    root,
    text="Cinema Reservation System",
    font=("Arial", 18, "bold")
).pack()

# Create a frame to organize the seat buttons in a grid.
frame = tk.Frame(root)
frame.pack()

reserved_label = tk.Label(root, text="Reserved: 0")
reserved_label.pack(pady=5)

free_label = tk.Label(root, text="Available: 30")
free_label.pack(pady=5)


# Update the reservation counters displayed on the window.
def update_count():
    reserved_count = sum(seats.values())
    free_count = rows * cols - reserved_count

    reserved_label.config(
        text="Reserved: " + str(reserved_count)
    )

    free_label.config(
        text="Available: " + str(free_count)
    )


# Reserve an available seat or cancel an existing reservation.
def seat_click(seat_number):
    if seats[seat_number] == False:
        # Mark the selected seat as reserved.
        seats[seat_number] = True
        buttons[seat_number].config(bg="red")
    else:
        # Mark the selected seat as available again.
        seats[seat_number] = False
        buttons[seat_number].config(bg="green")

    # Refresh the reservation counters.
    update_count()


# Create a button for every seat in the cinema.
for i in range(rows):
    for j in range(cols):
        # Give each seat a unique row-column number.
        seat_number = str(i + 1) + "-" + str(j + 1)

        # All seats are available when the program starts.
        seats[seat_number] = False

        # Create a button and connect it to the seat_click function.
        button = tk.Button(
            frame,
            text=seat_number,
            width=7,
            height=2,
            bg="green",
            command=lambda s=seat_number: seat_click(s)
        )

        # Place the seat button in the correct grid position.
        button.grid(row=i, column=j, padx=5, pady=5)

        # Save the button so it can be updated later.
        buttons[seat_number] = button


# Display the meaning of the seat colors.
tk.Label(
    root,
    text="Green: Available     Red: Reserved",
    font=("Arial", 11)
).pack(pady=15)

# Start the Tkinter event loop.
root.mainloop()
