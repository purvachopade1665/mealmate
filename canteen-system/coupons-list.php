<?php
include('config.php');

$today = date('Y-m-d');
$sql = "SELECT * FROM coupons WHERE expiry_date >= '$today'";
$res = mysqli_query($conn, $sql);
?>

<!DOCTYPE html>
<html>
<head>
    <title>Available Coupons</title>
    <style>
        body {
            background-color: #e0f7fa;
            font-family: Arial, sans-serif;
            text-align: center;
            padding-top: 50px;
        }

        ul {
            list-style: none;
            padding: 0;
        }

        li {
            background-color: #ffffff;
            border: 1px dashed #00b4d8;
            margin: 10px auto;
            padding: 15px;
            width: 300px;
            border-radius: 10px;
            color: #0077b6;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <h2>🎁 Available Offers</h2>
    <ul>
    <?php while ($row = mysqli_fetch_assoc($res)) { ?>
        <li><strong><?= $row['code'] ?></strong> - <?= $row['discount_percent'] ?>% OFF<br><small>Expires: <?= $row['expiry_date'] ?></small></li>
    <?php } ?>
    </ul>
</body>
</html>

