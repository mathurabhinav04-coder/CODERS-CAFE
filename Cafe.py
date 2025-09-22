def chai():
  print("You have selected chai")
  print("Price of chai is 10")
  price=10
  money=int(input("enter the amount you want to give:"))
  print(f"{money} you have given")
  if money>price:
    money-=price
    print(f"{money} returned to you")
    print("payment successful")
    print("Enjoy your chai")
  elif money==price:
    print("payment successful")
    print("Enjoy your chai")
  else:
    print("less money given")
    print(f"{price-money} more money needed")

    extra=int(input("please re-enter the remaning amonut:"))
    total=money+extra
    if total>=price:
     c=total-price
     print(f"{c} returned to you")
     print("payment successful")
     print("Enjoy your Chai")
    else:
     print(" still less money given")
     print(f"{price-total} more money needed")


def cappucino():
   print("You have selected cappucino")
   print("Price of cappucino is 100")
   price=100
   money=int(input("enter the amount you want to give:"))
   print(f"{money} you have given")
   if money>price:
    money-=price
    print(f"{money} returned to you")
    print("payment successful")
    print("Enjoy your cappucino")
   elif money==price:
    print("payment successful")
    print("Enjoy your cappucino")
   else:
    print("less money given")
    print(f"{price-money} more money needed")

    extra=int(input("please re-enter the remaning amonut:"))
    total=money+extra
    if total>=price:
     c=total-price
     print(f"{c} returned to you")
     print("payment successful")
     print("Enjoy your cappucino")
    else:
     print(" still less money given")
     print(f"{price-total} more money needed")

def latte():
   print("You have selected latte")
   print("Price of latte is 150")
   price=150
   money=int(input("enter the amount you want to give:"))
   print(f"{money} you have given")
   if money>price:
    money-=price
    print(f"{money} returned to you")
    print("payment successful")
    print("Enjoy your latte")
   elif money==price:
    print("payment successful")
    print("Enjoy your latte")
   else:
    print("less money given")
    print(f"{price-money} more money needed")

    extra=int(input("please re-enter the remaning amonut:"))
    total=money+extra
    if total>=price:
     c=total-price
     print(f"{c} returned to you")
     print("payment successful")
     print("Enjoy your latte")
    else:
     print(" still less money given")
     print(f"{price-total} more money needed")

def main():
  while True:
   print("___Welcome to our CODERS CAFE___")
   print("1. Chai")
   print("2. Cappucino")
   print("3. Latte")
   print("4. Exit")

   choice=input("enter your choice between 1 to 4:")
   if choice=='1':
    chai()
   elif choice=='2':
    cappucino()
   elif choice=='3':
    latte()
   elif choice=='4':
    print("Thank you for visiting our cafe")
    break
   else:
    print("invalid choice")

main()