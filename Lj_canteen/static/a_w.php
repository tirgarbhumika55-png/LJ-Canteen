<?php 
session_start();
include("conn.php");
?>


<?php 
		if(isset($_POST['add'])){
			 $no  = $_POST['no'];
			$name = $_POST['name'];
			$brand = $_POST['brand'];
			$price = $_POST['price'];
			 
		 
			$sql = " INSERT INTO watch (name,brand,price) VALUES  ('$name','$brand','$price');";
			$data = mysqli_query($con,$sql);

			if($data){
				echo "<script>alert('add Sucessfully.')</script>";
			}
			else{
				echo "<script>alert('Unable to add')</script>";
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

 <p style="position:
absolute; color: white ;font-family: sans-serif; font-size: 20px;margin-left: 110px;margin-left:20px;margin-top: 120px;">Name</p>

 <p style="position: absolute; color:
white ;font-family: sans-serif; font-size: 20px;margin-left: 200;margin-left:20px;margin-top:205px;">brand</p> 

<p style="position: absolute; color: white ;font-family: sans-serif; font-size: 20px; margin-left: 300px;margin-left:20px;margin-top:290px;">price</p> 	

<h2 style="position:absolute;color: white;margin-left: 180px;">Add</h2>

			<input type="text" name="name" style="position: absolute; margin-top:110px;margin-left: 100px;width: 280px;background-color: transparent;border-color: white;color: white;border-radius: 10px;height:40px;color: ;"><br><br>
			<input type="text" name="brand"style="position: absolute; margin-top:160px;margin-left: 100px;width: 280px;background-color: transparent;border-color: white;color: white;border-radius: 10px;height:40px;color: ;" ><br><br>
			<input type="text" name="price" style="position: absolute; margin-top:210px;margin-left: 100px;width: 280px;background-color: transparent;border-color: white;color: white;border-radius: 10px;height:40px;color: ;"><br><br>
 	

            
<input type="submit" name="add" value="add " style="margin-top: 400px; width: 90%;margin-left:20px;height: 40px; border-radius: 10px; background-color: white;border-color: white;color: #191919;"><br>
	</form>
</div>
</body>

</html>