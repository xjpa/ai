## 1. Integers and Floats ##

personal_apps = 0
personal_apps += 1.99
gift_apps = 6.99
gift_apps *= 3
print(personal_apps)
print(gift_apps)

## 2. Conversion Between Types ##

personal_apps = 0
personal_apps += 1.99

gift_apps = 6.99
gift_apps *= 3 

print(personal_apps)
print(gift_apps)

# Update the values of personal_apps and gift_apps
# Write your code below this line
personal_apps = round(personal_apps)
gift_apps = int(gift_apps)
print(personal_apps)
print(gift_apps)

## 3. Strings ##

app_name = "Minecraft: Pocket Edition"
average_rating = "4.5"
total_ratings = "522012"
print(app_name)

## 4. Escaping Special Characters ##

slogan = "Meta\'s AI slogan is \"Explore. Create. Do More.\""
print(slogan)

## 5. String Concatenation ##

facebook = "Facebook\'s rating is"
fb_rating_str = "3.5"
fb = facebook + " " + fb_rating_str
print(fb)

## 6. String Conversion ##

facebook = "Facebook\'s rating is"
fb_rating = 3.5
fb_rating_str = str(fb_rating)
fb = facebook + " " + fb_rating_str
print(fb)

## 7. Multi-line Strings ##

example = '''Facebook's parent company, Meta, created numerous AI chatbots with 'unique personalities'.
Meta's AI slogan is "Explore. Create. Do More."
'''
print(example)