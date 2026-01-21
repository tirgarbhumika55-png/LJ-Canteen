<html>
<style >
	BODY{
		background-image: url(R.jpeg);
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

</style>
<body>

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


<div class="div_teg">

<form method="POST" action="">
<input type="text" name="name" style=" width:290px;height: 30px; border-radius: 10px;background-color: transparent;border-color:white;color: white;  ">

<input type="submit" name="submit" style=" width:100px;height:25px;background-color: transparent;border-color: white;color: white;border-radius: 10px;">

</form>


<p style="position: absolute; color: white ;font-family: sans-serif; font-size: 20px; margin-left: 20px;">  ID</p> <p style="position:
absolute; color: white ;font-family: sans-serif; font-size: 20px;margin-left: 110px;">Name</td> <p style="position: absolute; color:
white ;font-family: sans-serif; font-size: 20px;margin-left: 200;">brand</p> <p style="position: absolute; color: white ;font-family: sans-serif; font-size: 20px; margin-left: 300px;">price</p> 	
<div class="table"> 



	<table style="border: solid 3px white;"> <br> <br>  <tr>


<br>
<td><?php if(isset($_POST['submit'])){echo $result['no'];}?></td>
<td><?php if(isset($_POST['submit'])){echo $result['name'];}?></td> 
<td><?php if(isset($_POST['submit'])){echo $result['brand'];}?></td>
 <td><?php if(isset($_POST['submit'])){echo $result['price'];}?></td>
		 
				</tr>
	</table>
</div>
	</div>
</body>

</html>