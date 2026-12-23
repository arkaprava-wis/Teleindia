

$(function () {
  "use strict";


  /* scrollar */

  new PerfectScrollbar(".notify-list")

  new PerfectScrollbar(".search-content")

  // new PerfectScrollbar(".mega-menu-widgets")



  /* toggle button */

  $(".btn-toggle").click(function () {
    $("body").hasClass("toggled") ? ($("body").removeClass("toggled"), $(".sidebar-wrapper").unbind("hover")) : ($("body").addClass("toggled"), $(".sidebar-wrapper").hover(function () {
      $("body").addClass("sidebar-hovered")
    }, function () {
      $("body").removeClass("sidebar-hovered")
    }))
  })




  /* menu */

  $(function () {
    $('#sidenav').metisMenu();
  });

  $(".sidebar-close").on("click", function () {
    $("body").removeClass("toggled")
  })



  /* dark mode button */

  $(".dark-mode i").click(function () {
    $(this).text(function (i, v) {
      return v === 'dark_mode' ? 'light_mode' : 'dark_mode'
    })
  });


  $(".dark-mode").click(function () {
    $("html").attr("data-bs-theme", function (i, v) {
      return v === 'dark' ? 'light' : 'dark';
    })
  })


  /* sticky header */

  $(document).ready(function () {
    $(window).on("scroll", function () {
      if ($(this).scrollTop() > 60) {
        $('.top-header .navbar').addClass('sticky-header');
      } else {
        $('.top-header .navbar').removeClass('sticky-header');
      }
    });
  });


  /* email */

  $(".email-toggle-btn").on("click", function() {
    $(".email-wrapper").toggleClass("email-toggled")
  }), $(".email-toggle-btn-mobile").on("click", function() {
    $(".email-wrapper").removeClass("email-toggled")
  }), $(".compose-mail-btn").on("click", function() {
    $(".compose-mail-popup").show()
  }), $(".compose-mail-close").on("click", function() {
    $(".compose-mail-popup").hide()
  }), 


  /* chat */

  $(".chat-toggle-btn").on("click", function() {
    $(".chat-wrapper").toggleClass("chat-toggled")
  }), $(".chat-toggle-btn-mobile").on("click", function() {
    $(".chat-wrapper").removeClass("chat-toggled")
  }),



  /* switcher */

  $("#BlueTheme").on("click", function () {
    $("html").attr("data-bs-theme", "blue-theme")
  }),

  $("#LightTheme").on("click", function () {
    $("html").attr("data-bs-theme", "light")
  }),

    $("#DarkTheme").on("click", function () {
      $("html").attr("data-bs-theme", "dark")
    }),

    $("#SemiDarkTheme").on("click", function () {
      $("html").attr("data-bs-theme", "semi-dark")
    }),

    $("#BoderedTheme").on("click", function () {
      $("html").attr("data-bs-theme", "bodered-theme")
    })



  /* search control */

  $(".search-control").click(function () {
    $(".search-popup").addClass("d-block");
    $(".search-close").addClass("d-block");
  });


  $(".search-close").click(function () {
    $(".search-popup").removeClass("d-block");
    $(".search-close").removeClass("d-block");
  });


  $(".mobile-search-btn").click(function () {
    $(".search-popup").addClass("d-block");
  });


  $(".mobile-search-close").click(function () {
    $(".search-popup").removeClass("d-block");
  });




  /* menu active */

  $(function () {
    function setActiveSidebarLink(link) {
      $(".metismenu li").removeClass("mm-active mm-show current");
      var activeItem = $(link).parent("li").addClass("mm-active current");
      var parent = activeItem;
      while (parent.is("li")) {
        parent = parent.parent("ul").parent("li").addClass("mm-active mm-show");
      }
      activeItem[0].scrollIntoView({block: "nearest"});
    }

    function loadDashboardPage(url, addHistory) {
      fetch(url, {headers: {"X-Requested-With": "XMLHttpRequest"}})
        .then(function (response) {
          if (!response.ok) throw new Error("Dashboard page failed to load");
          return response.text();
        })
        .then(function (html) {
          var parsed = new DOMParser().parseFromString(html, "text/html");
          var newContent = parsed.querySelector(".main-content");
          var currentContent = document.querySelector(".main-content");
          if (!newContent || !currentContent) {
            window.location.href = url;
            return;
          }
          currentContent.innerHTML = newContent.innerHTML;
          if (addHistory) history.pushState({dashboardSpa: true}, "", url);
          document.title = parsed.title || document.title;
          window.scrollTo(0, 0);
        })
        .catch(function () {
          window.location.href = url;
        });
    }

    $(".metismenu li a").on("click", function (event) {
      var link = this;
      var url = new URL(link.href, window.location.origin);
      if (url.origin !== window.location.origin || url.pathname.indexOf("/backend/") !== 0) return;
      event.preventDefault();
      setActiveSidebarLink(link);
      localStorage.setItem("teleindia-active-sidebar-link", link.href);
      loadDashboardPage(url.href, true);
    });

    var savedSidebarLink = localStorage.getItem("teleindia-active-sidebar-link");

    var currentPath = window.location.pathname.replace(/\/+$/, "") || "/";
    var bestMatch = null;
    var bestLength = -1;

    $(".metismenu li a").each(function () {
      var link = new URL(this.href, window.location.origin);
      var linkPath = link.pathname.replace(/\/+$/, "") || "/";
      if (linkPath === "/" || currentPath === "/" || currentPath.indexOf(linkPath) !== 0) return;

      var boundary = currentPath.length === linkPath.length || currentPath.charAt(linkPath.length) === "/";
      if (boundary && linkPath.length > bestLength) {
        bestMatch = this;
        bestLength = linkPath.length;
      }
    });

    if (!bestMatch && savedSidebarLink) {
      $(".metismenu li a").each(function () {
        if (this.href === savedSidebarLink) bestMatch = this;
      });
    }

    if (bestMatch) {
      setActiveSidebarLink(bestMatch);
    } else {
      var templateCurrent = $(".metismenu li.current").first();
      if (templateCurrent.length) templateCurrent[0].scrollIntoView({block: "nearest"});
    }

    window.addEventListener("popstate", function () {
      loadDashboardPage(window.location.href, false);
    });
  });



});










