# Design a Python program to simulate a ticket booking system for a cinema hall. Each
# ticket should have attributes such as movie name, show time, seat number, and ticket
# price. Use a constructor to initialize these attributes when creating a ticket. Implement
# methods to display ticket details and calculate the total price for multiple tickets.
# Simulate booking multiple tickets, display each ticket’s details, and show the total
# amount to be paid.

class Ticket:
    def __init__(self,movieName,showTime,seatNumber,price):
        self.movieName=movieName
        self.showTime=showTime
        self.seatNumber=seatNumber
        self.price=price
    def display(self):
        return (f'Movie: {self.movieName}\nShow time: {self.showTime}\nSeat number: {self.seatNumber}\nPrice:{self.price}')
n=int(input('Enter number of tickets you want to book: '))
tot=0
for i in range(n):
    print(f'Enter details for ticket {i+1}: ')
    movie=input('Enter movie name: ')
    time=input('Enter show time: ')
    seat=int(input('Enter seat number: '))
    price=int(input('Enter price: '))
    ob=Ticket(movie,time,seat,price)
    print(ob.display())
    tot+=price
print('Total Amount= ',tot)