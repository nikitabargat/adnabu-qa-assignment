# Test Cases – Product Search & Add to Cart

---

### TC01 – Search for a Valid Product

Precondition:
Store is accessible and unlocked with password.

Steps:
1. Open the store homepage.
2. Click the search icon.
3. Enter "Snowboard" in the search field.
4. Click the search button.

Expected Result:
Relevant snowboard products should be displayed on the search results page.

---

### TC02 – Search Using Partial Keyword

Steps:
1. Click the search icon.
2. Enter "Snow".
3. Click search.

Expected Result:
Products related to snowboard should appear in the search results.

---

### TC03 – Search with Invalid Product Name (Negative)

Steps:
1. Click the search icon.
2. Enter "abcdef123".
3. Click search.

Expected Result:
System should display a message indicating no products found.

---

### TC04 – Search with Empty Input (Edge Case)

Steps:
1. Click the search icon.
2. Leave the search field empty.
3. Click search.

Expected Result:
Search should not execute or default results should be shown.

---

### TC05 – Add Product to Cart

Steps:
1. Search for "Snowboard".
2. Select the first product from results.
3. Click "Add to Cart".

Expected Result:
Product should be successfully added to the cart.

---

### TC06 – Add Same Product Multiple Times

Steps:
1. Search for "Snowboard".
2. Select a product.
3. Click "Add to Cart" twice.

Expected Result:
Cart quantity should increase accordingly.