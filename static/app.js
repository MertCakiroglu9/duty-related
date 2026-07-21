function darkMode(){

    document.body.classList.toggle("dark");


    if(
        document.body.classList.contains("dark")
    ){

        localStorage.setItem(
            "tema",
            "dark"
        );

    }

    else{

        localStorage.setItem(
            "tema",
            "light"
        );

    }

}



window.onload=function(){

    let tema =
    localStorage.getItem("tema");


    if(tema==="dark"){

        document.body.classList.add("dark");

    }

}
