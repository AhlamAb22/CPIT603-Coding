table = [[8, 7, 6], [5, 9, 4]]  # table
supply = [90, 70]  # supply
demand = [50, 40, 60]  # demand

startR = 0  # start row
startC = 0  # start col
ans = 0
# loop runs until it reaches the bottom right corner
while(startR != len(table) and startC != len(table[0])):
    # if demand is greater than supply
    if(supply[startR] <= demand[startC]):
        ans += supply[startR] * table[startR][startC]
        # subtract the value of supply from the demand
        demand[startC] -= supply[startR]
        startR += 1
    # if supply is greater than demand
    else:
        ans += demand[startC] * table[startR][startC]
        # subtract the value of demand from the supply
        supply[startR] -= demand[startC]
        startC += 1


print("The initial feasible basic solution for this unbalanced transpotation problem is: \n", ans)