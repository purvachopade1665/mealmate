<?php
session_start();
if(!isset($_SESSION['user_id'])){
    header("Location: login.php");
    exit;
}

$conn = new mysqli("localhost", "root", "", "canteen_db");
$res = $conn->query("SELECT * FROM food_items");
?>

<!DOCTYPE html>
<html>
<head>
    <title>Menu – Canteen</title>
    <style>
        body {
            background: linear-gradient(135deg, #d0f0ff, #f3fcff);
            font-family: 'Segoe UI', sans-serif;
            margin: 0;
            padding: 20px;
        }

        h2 {
            text-align: center;
            color: #0077b6;
            margin-bottom: 30px;
        }

        .grid {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 20px;
        }

        .card {
            background: white;
            border-radius: 15px;
            box-shadow: 0 6px 16px rgba(0,0,0,0.1);
            width: 250px;
            padding: 15px;
            text-align: center;
            transition: transform 0.2s;
        }

        .card:hover {
            transform: translateY(-5px);
        }

        .card img {
            width: 100%;
            height: 160px;
            object-fit: cover;
            border-radius: 10px;
        }

        .card h3 {
            font-size: 20px;
            color: #0096c7;
            margin: 10px 0 5px;
        }

        .card p {
            font-size: 14px;
            color: #555;
            margin-bottom: 10px;
        }

        .price {
            font-weight: bold;
            color: #0077b6;
            font-size: 16px;
        }

        .add-to-cart {
            background: #0077b6;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 30px;
            font-size: 14px;
            cursor: pointer;
            margin-top: 10px;
            transition: background 0.3s ease;
        }

        .add-to-cart:hover {
            background: #005f8f;
        }

        .logout {
            position: absolute;
            top: 20px;
            right: 30px;
        }

        .logout a {
            background: #00b4d8;
            color: white;
            padding: 10px 20px;
            border-radius: 30px;
            text-decoration: none;
            font-size: 14px;
            transition: background 0.3s ease;
        }

        .logout a:hover {
            background: #0096c7;
        }

        .view-cart {
            text-align: center;
            margin: 20px 0;
        }

        .view-cart a {
            background: #52b788;
            padding: 10px 20px;
            color: white;
            border-radius: 25px;
            text-decoration: none;
            font-size: 16px;
        }

        .view-cart a:hover {
            background: #40916c;
        }
    </style>
</head>
<body>

    <div class="logout">
        <a href="logout.php">👋 Logout</a>
    </div>

    <h2>Welcome <?= $_SESSION['name'] ?>! 🍽 Browse Our Menu</h2>

    <!-- View Cart Button -->
    <div class="view-cart">
        <a href="cart.php">🛒 View Cart</a>
    </div>

    <div class="grid">
        <?php while($row = $res->fetch_assoc()): ?>
        <div class="card">
            <img src="uploads/<?= $row['image'] ?>" alt="<?= $row['name'] ?>">
            <h3><?= $row['name'] ?></h3>
            <p><?= $row['description'] ?></p>
            <div class="price">₹<?= $row['price'] ?></div>
            
            <!-- Add to Cart Button -->
            <form method="POST" action="add_to_cart.php">
                <input type="hidden" name="food_id" value="<?= $row['id'] ?>">
                <input type="hidden" name="food_name" value="<?= $row['name'] ?>">
                <input type="hidden" name="food_price" value="<?= $row['price'] ?>">
                <input type="submit" value="Add to Cart" class="add-to-cart">
            </form>
        </div>
        <?php endwhile; ?>
    </div>

</body>
</html>


