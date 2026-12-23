# Cinema Seat Reservation System

A simple desktop cinema seat reservation application built with Python and Tkinter. The interface displays a 5-by-6 seating layout and lets users reserve seats or cancel existing reservations.

## Features

- Display 30 seats in a 5-row by 6-column layout.
- Reserve an available seat by clicking its button.
- Cancel a reservation by clicking the reserved seat again.
- Use colors to show seat status:
  - Green: Available
  - Red: Reserved
- Automatically update the number of reserved and available seats.

## Requirements

- Python 3
- Tkinter (usually included with standard Python installations)

No third-party Python packages are required.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sepidl/my-cinema-reservation.git
cd my-cinema-reservation
```

### 2. Run the application

On Windows:

```bash
py cinema.py
```

On macOS or Linux:

```bash
python3 cinema.py
```

A desktop window will open with the cinema seating layout.

## How to Use

1. Run the application.
2. Select a green seat to reserve it. The seat turns red.
3. Select a red seat to cancel its reservation. The seat turns green.
4. Check the labels to see the updated reserved and available seat counts.

## Seat Layout

The cinema currently has:

- **Rows:** 5
- **Seats per row:** 6
- **Total seats:** 30

## Project Structure

```text
my-cinema-reservation/
└── cinema.py
```

## Notes

- Reservation information is stored in memory while the application is running.
- Reservations are not saved after the application is closed.
- The application uses Tkinter for its graphical user interface.

## Contributing

Suggestions and bug reports are welcome! Open an [Issue](https://github.com/sepidl/my-cinema-reservation/issues) to report a problem or suggest an improvement. You can also submit a Pull Request with your changes.

## License

No license has been specified for this project yet. All rights are reserved by the repository owner unless a license is added.
