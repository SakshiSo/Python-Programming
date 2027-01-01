def ChkPrime(No):
    i = 0
    for i in range(2, No):
        if (No % i == 0):
            return False
        
    return True

        