symbols = '$%^&*'
codes = []
for symbol in symbols:
    codes.append(ord(symbol))

# ord() function returns the Unicode code point of a character
codes = [ord(symbol) for symbol in symbols]

codes = [ord(s) for s in symbols if ord(s) > 36]

codes = list(filter(lambda c: c > 36, map(ord, symbols)))

tuple(ord(symbol) for symbol in symbols)

colors = ['black', 'white']
sizes = ['S', 'M', 'L']
shirts
print(codes)