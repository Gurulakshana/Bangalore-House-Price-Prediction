function getBathValue() {
  var uiBathrooms = document.getElementsByName("uiBathrooms");
  for (var i = 0; i < uiBathrooms.length; i++) {
    if (uiBathrooms[i].checked) {
      return parseInt(uiBathrooms[i].value);
    }
  }
  return -1; // Invalid Value
}

function getBHKValue() {
  var uiBHK = document.getElementsByName("uiBHK");
  for (var i = 0; i < uiBHK.length; i++) {
    if (uiBHK[i].checked) {
      return parseInt(uiBHK[i].value);
    }
  }
  return -1; // Invalid Value
}

function onClickedEstimatePrice() {
  console.log("=== Estimate price button clicked ===");
  var sqft = document.getElementById("uiSqft");
  var bhk = getBHKValue();
  var bathrooms = getBathValue();
  var location = document.getElementById("uiLocations");
  var estPrice = document.getElementById("uiEstimatedPrice");

  // Validate inputs
  if (!sqft.value || sqft.value <= 0) {
    alert("Please enter a valid square feet value");
    return;
  }

  if (bhk == -1) {
    alert("Please select BHK");
    return;
  }

  if (bathrooms == -1) {
    alert("Please select number of bathrooms");
    return;
  }

  if (!location.value) {
    alert("Please select a location");
    return;
  }

  var url = "http://127.0.0.1:5000/predict_home_price";

  var postData = {
    total_sqft: parseFloat(sqft.value),
    bhk: bhk,
    bath: bathrooms,
    location: location.value,
  };

  console.log("Sending POST request to:", url);
  console.log("Data:", postData);
  console.log("Data JSON:", JSON.stringify(postData));

  // Use traditional form submission approach via jQuery
  $.ajax({
    type: "POST",
    url: url,
    data: postData,
    dataType: "json",
    success: function (data) {
      console.log("SUCCESS - Response data:", data);
      if (data.estimated_price) {
        estPrice.innerHTML = "<h2>Estimated Price: " + data.estimated_price.toString() + " Lakhs</h2>";
        console.log("Price displayed successfully");
      }
    },
    error: function (error) {
      console.error("ERROR - Status:", error.status);
      console.error("Response Text:", error.responseText);
      if (error.responseJSON) {
        console.error("Server error:", error.responseJSON.error);
        alert("Error: " + error.responseJSON.error);
      } else {
        alert("Error predicting price. Server response: " + error.responseText);
      }
    }
  });
}

function onPageLoad() {
  console.log("document loaded");
  var url = "http://127.0.0.1:5000/get_location_names";
  $.get(url, function (data, status) {
    console.log("got response for get_location_names request");
    if (data) {
      var locations = data.locations;
      var uiLocations = document.getElementById("uiLocations");
      $("#uiLocations").empty();
      $("#uiLocations").append(new Option("Choose a Location", "", true, true));
      for (var i = 0; i < locations.length; i++) {
        var opt = new Option(locations[i]);
        $("#uiLocations").append(opt);
      }
    }
  }).fail(function (error) {
    console.error("Error loading locations:", error);
    alert("Could not load locations. Please ensure the server is running.");
  });
}

window.onload = onPageLoad;
