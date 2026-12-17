<?php

session_start();
$input_uname = $_GET['username'];
$input_pwd = $_GET['Password'];
$hashed_pwd = sha1($input_pwd);

function getDB() {
    $dbhost = "10.9.0.6";
    $dbuser = "seed";
    $dbpass = "dees";
    $dbname = "sqllab_users";
    $conn = new mysqli($dbhost, $dbuser, $dbpass, $dbname);
    if ($conn->connect_error) {
        die("Connection failed: " . $conn->connect_error . "\n");
    }
    return $conn;
}

$conn = getDB();

$stmt = $conn->prepare(
    "SELECT id, name, eid, salary, birth, ssn, phoneNumber, address, email, nickname, Password
     FROM credential
     WHERE name = ? AND Password = ?"
);
$stmt->bind_param("ss", $input_uname, $hashed_pwd);
$stmt->execute();
$stmt->bind_result($id, $name, $eid, $salary, $birth, $ssn, $phoneNumber, $address, $email, $nickname, $pwd);
$stmt->fetch();
$stmt->close();

if ($id) {
    echo "Successfully logged in as: $name";
} else {
    echo "Authentication failed.";
}

$conn->close();
?>
