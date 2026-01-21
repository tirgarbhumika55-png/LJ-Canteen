<?php 
session_start();
include("conn.php");
?>

<?php

if(isset($_POST['submit'])){ 

$name = $_POST['name'];


 $sql = " SELECT * FROM watch where name = '$name' ";

$ans= mysqli_query($con,$sql);

   $result = mysqli_fetch_assoc($ans);
			
			if(!$result){
				echo "<script>alert('No data Found')</script>";
			}
		 
		}

?>

<?php 
		if(isset($_POST['modify'])){
			$no  = $_POST['no_2'];
			$name = $_POST['name_2'];
			$brand = $_POST['brand_2'];
			$price = $_POST['price_2'];
		 
			$sql = " UPDATE watch SET name = '$name', brand = '$brand', price = '$price' WHERE name = '$name'";

			$data = mysqli_query($con,$sql);

			if($data){
				echo "<script>alert('Modify Sucessfully.')</script>";
			}
			else{
				echo "<script>alert('Unable to Modify')</script>";
			}
		}
	?>

<html>
<body>
<style>

	body{
background-image: url(r.jpeg);

	}
		.div_teg{
	

	 background-color: rgba(0, 0, 0,0.8);
box-shadow: 0 8px 32px 0 rgba( 31, 38, 135, 0.37 );
backdrop-filter: blur( 2.5px );
backdrop-filter: blur( 2.5px );
border-radius: 10px;
border: 1px solid rgba( 255, 255, 255, 0.18 );
width: 400px;
height: 600px;
margin-left: 420px;
margin-top: 200px;
padding:10px;
padding-top: 20px;
	}

	th{
		color: white;
		width: 100px;
	}

td{
		color: white;
		width: 100px;
		 font-size: 16px;
		padding-right:0px;
	}
.magic:hover{
	background-color:white;
	color: black;
}

</style>
<div class="div_teg">
<form method="POST" action="">




			<input type="text" name="name" style=" width:290px;height: 30px; border-radius: 10px;background-color: transparent;border-color:white;color: white;  "><br><br>

<input type="submit" name="submit" value="search" style=" width:100px;height:25px;background-color: transparent;border-color: white;color: white;border-radius: 10px;position: absolute; margin-top: -45px;margin-left: 300px;">
	



<p style="position: absolute; color: white ;font-family: sans-serif; font-size: 20px; margin-left: 35px;margin-top: 68px;">  ID</p>

 <p style="position:
absolute; color: white ;font-family: sans-serif; font-size: 20px;margin-left: 110px;margin-left:20px;margin-top: 135px;">Name</p>

 <p style="position: absolute; color:
white ;font-family: sans-serif; font-size: 20px;margin-left: 200;margin-left:20px;margin-top:210px;">brand</p> 

<p style="position: absolute; color: white ;font-family: sans-serif; font-size: 20px; margin-left: 300px;margin-left:20px;margin-top:280px;">price</p> 	


            <input type="text" value="<?php if(isset($_POST['submit'])){echo $result['no'];} ?>" name="no_2" style="position: absolute; margin-top:60px;margin-left: 100px;width: 280px;background-color: transparent;border-color: white;color: white;border-radius: 10px;height:40px;color: ;">
           
            <input type="text" value="<?php if(isset($_POST['submit'])){echo $result['name'];} ?>" name="name_2" style="position: absolute;margin-top:130px;margin-left: 100px;width: 280px;background-color: transparent;border-color: white;color: white;border-radius: 10px;height:40px;">
            
            <input type="text" value="<?php if(isset($_POST['submit'])){echo $result['brand'];} ?>" name="brand_2" style="position: absolute;margin-top:200px;margin-left: 100px;width: 280px;background-color: transparent;border-color: white;color: white;border-radius: 10px;height:40px;">
            
            <input type="text" value="<?php if(isset($_POST['submit'])){echo $result['price'];} ?>" name="price_2" style="position: absolute;margin-top:280px;margin-left: 100px;width: 280px;background-color: transparent;border-color: white;color: white;border-radius: 10px;height:40px;">

<input type="submit" name="modify" value="modify" style="margin-top: 400px; width: 90%;margin-left:20px;height: 40px; border-radius: 10px; background-color: white;border-color: white;color: #191919;" ><br>
	</form>
</div>
</body>

</html>