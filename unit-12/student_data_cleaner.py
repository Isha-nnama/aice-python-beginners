
raw_name = "   chinedu   okafor  \n"
raw_email = "  Chinedu.Okafor@Example.COM   "
raw_phone = "  +234 - 803 - 123 - 4567  "

clean_name = " ".join(raw_name.strip().split()).title()
clean_email = raw_email.strip().lower()
clean_phone = raw_phone.strip().replace(" ", "").replace("-", "")

is_valid_email = "@" in clean_email and "." in clean_email
is_valid_phone = len(clean_phone) >= 11

print("=" * 35)
print("CLEANED USER PROFILE")
print("=" * 35)
print(f"Name:  {clean_name}")
print(f"Email: {clean_email} (Valid: {is_valid_email})")
print(f"Phone: {clean_phone} (Valid: {is_valid_phone})")
print("=" * 35)

