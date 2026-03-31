"""You decide to add a pink flamingo lawn ornament every 2 feet around the perimeter of your yard. How many flamingos do you need to purchase?

Task: 
Given the length and width of your rectangular yard, determine how many flamingos your should buy to put one every 2 feet along the edges of your yard.

Input Format: 
Two integer values that represent the length and width of your front yard."""

length = int(input())
width = int(input())


"""Output Format: 
An integer that represents the total number of flamingos that you should purchase."""

perimeter = (length + width)*2


total_flamingos = int(perimeter/2)
print(total_flamingos)