<?php
$conn = new mysqli("localhost", "root", "", "canteen_db");

if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $name = $_POST['name'];
    $desc = $_POST['description'];
    $price = $_POST['price'];
    
    // Image upload
    $image_name = $_FILES['image']['name'];
    $tmp = $_FILES['image']['tmp_name'];
    move_uploaded_file($tmp, "uploads/" . $image_name);

    $sql = "INSERT INTO food_items (name, description, price, image)
            VALUES ('$name', '$desc', '$price', '$image_name')";
    
    if ($conn->query($sql)) {
        echo "✅ Food added successfully!";
    } else {
        echo "❌ Error: " . $conn->error;
    }
}
?>

<!DOCTYPE html>
<html>
<head>
    <title>Add Food</title>
</head>
<body>
    <h2>Add New Food Item</h2>
    <form method="POST" enctype="multipart/form-data">
        <label>Food Name:</label><br>
        <input type="text" name="name" required><br><br>

        <label>Description:</label><br>
        <textarea name="description" required></textarea><br><br>

        <label>Price (₹):</label><br>
        <input type="number" name="price" required><br><br>

        <label>Upload Image:</label><br>
        <input type="file" name="image" required><br><br>

        <button type="submit">Add Food</button>
    </form>
</body>
</html>
