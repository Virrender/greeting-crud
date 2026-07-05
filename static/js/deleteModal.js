
  let currentDeleteForm=null;
  function openDeleteModal(button){
    currentDeleteForm=button.closest("form")
    document
          .getElementById("deleteModal")
          .classList.remove("hidden");
    
  }

  function closeDeleteModal(){
    document 
            .getElementById("deleteModal")
            .classList.add("hidden");
    
    currentDeleteForm=null;
}

function confirmDelete(){
    
  if(currentDeleteForm){
    currentDeleteForm.submit();

    currentDeleteForm=null;
  }
}

