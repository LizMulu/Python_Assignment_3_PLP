# Function to calculate discounted price
def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying discount.
    Only applies discount if discount_percent >= 20.

    Parameters:
        price (float): Original price of the item.
        discount_percent (float): Discount percentage.

    Returns:
        float: Final price after discount (or original price if discount < 20).
    """
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price


# Prompt user for input
try:
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Calculate final price
    final_price = calculate_discount(price, discount_percent)

    # Display result
    if discount_percent >= 20:
        print(f"Final price after {discount_percent}% discount: {final_price:.2f}")
    else:
        print(f"No discount applied. Original price: {final_price:.2f}")

except ValueError:
    print("Invalid input. Please enter numeric values for price and discount.")
