def clean_name(name):
    """Return a 'cleaned' version of the name."""
    name = name.strip()  # Remove leading and trailing whitespace
    name = name.title()  # Capitalize the first letter of each word
    return name 

print(clean_name("   john doe   "))  # Output: "John Doe"   

