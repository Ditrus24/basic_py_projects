principle = 0 
rate = 0
time = 0

def simple_interest(principle, rate, time):
    return (principle*rate*time)/100

def compound_interest(principle, rate, time):
    return principle*(pow((1+rate/100), time))

def main():
    principle = float(input("Enter the principle amount: "))
    rate = float(input("Enter the rate of interest: "))
    time = float(input("Enter the time period: "))
    print("Simple interest: ", simple_interest(principle, rate, time))
    print("Compound interest: ", compound_interest(principle, rate, time))

if __name__ == "__main__":
    main()