from functools import reduce 

salaries = [20000, 30000, 40000, 50000]
#lambda functions are used to  write oneline function

updated_salaries = list(map(lambda s: s + (s * 0.10), salaries))   #using map we can apply to one individual


high_salaries = list(filter(lambda s: s > 30000, updated_salaries)) #to get filtered output using filter


total_payout = reduce(lambda a, b: a + b, high_salaries) #to reduce the iterable to single value

print("Updated Salaries:", updated_salaries)
print("High Salaries:", high_salaries)
print("Total Payout:", total_payout)