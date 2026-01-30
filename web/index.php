<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml">
<head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no" />
    <link rel="icon" href="data:,">

    <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/font-awesome/4.7.0/css/font-awesome.min.css" />
    <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.5.0/css/bootstrap.min.css" />
    <title>Search Query API Test</title>

    <style>
        body {
            background-color: #f8f9fa;
            padding: 20px;
        }
        .container {
            max-width: 1200px;
        }
        .section1 {
            background-color: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
        .section2 {
            background-color: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        .available_text {
            color: #007bff;
            margin-bottom: 30px;
        }
        .submit_btn {
            background-color: #007bff;
            border-color: #007bff;
            font-weight: bold;
        }
        .submit_btn:hover {
            background-color: #0056b3;
            border-color: #0056b3;
        }
        .table-responsive {
            margin-top: 20px;
        }
        .table {
            margin-bottom: 0;
        }
        .row1 {
            margin-right: 10px;
        }
        .link {
            color: #007bff;
            text-decoration: none;
        }
        .link:hover {
            text-decoration: underline;
        }
        .modal-content {
            border-radius: 8px;
        }
        .modal-header {
            background-color: #007bff;
            color: white;
            border-radius: 8px 8px 0 0;
        }
        .modal-header .modal-title {
            color: white;
        }
    </style>
</head>
<body>
    <div class="container">
        <section class="section1">
            <h3 class="text-center pb-3 available_text">Search Query API Test</h3>

            <div class="row">
                <div class="col-sm-12 col-md-6">
                    <div class="form-group row">
                        <label for="txtSEARCHTEXT" class="col-md-4 col-form-label text-right">Search Text:</label>
                        <div class="col-md-7">
                            <input type="text" class="form-control" id="txtSEARCHTEXT" placeholder="Search in title, purpose, or content" />
                        </div>
                    </div>
                    <div class="form-group row">
                        <label for="txtTAGS" class="col-md-4 col-form-label text-right">Tags:</label>
                        <div class="col-md-7">
                            <input type="text" class="form-control" id="txtTAGS" placeholder="Comma-separated tags" />
                        </div>
                    </div>
                    <div class="form-group row">
                        <label for="txtCATEGORIES" class="col-md-4 col-form-label text-right">Categories:</label>
                        <div class="col-md-7">
                            <input type="text" class="form-control" id="txtCATEGORIES" placeholder="Comma-separated categories" />
                        </div>
                    </div>
                </div>

                <div class="col-sm-12 col-md-6">
                    <div class="form-group row">
                        <label for="txtDEPARTMENTS" class="col-md-4 col-form-label text-right">Departments:</label>
                        <div class="col-md-7">
                            <input type="text" class="form-control" id="txtDEPARTMENTS" placeholder="Comma-separated departments" />
                        </div>
                    </div>
                    <div class="form-group row">
                        <label for="txtDATEFROM" class="col-md-4 col-form-label text-right">Date From:</label>
                        <div class="col-md-7">
                            <input type="date" class="form-control" id="txtDATEFROM" />
                        </div>
                    </div>
                    <div class="form-group row">
                        <label for="txtDATETO" class="col-md-4 col-form-label text-right">Date To:</label>
                        <div class="col-md-7">
                            <input type="date" class="form-control" id="txtDATETO" />
                        </div>
                    </div>
                </div>
            </div>

            <div class="row">
                <div class="col-sm-12 col-md-6"></div>
                <div class="col-sm-12 col-md-6">
                    <div class="form-group row">
                        <label for="status" class="col-md-9 col-form-label text-right"></label>
                        <div class="col-md-3">
                            <button id="lnkSEARCH" type="button" class="submit_btn btn btn-block">SEARCH</button>
                        </div>
                    </div>
                </div>
            </div>

            <div class="row">
                <div class="col-sm-12 col-md-8">
                    <div class="form-inline mb-2">
                        <label for="ddlPAGESIZE" class="mb-2 row1">Results per page:</label>
                        <select id="ddlPAGESIZE" class="custom-select custom-select-sm ml-2 mr-2">
                            <option value="10">10</option>
                            <option value="25" selected>25</option>
                            <option value="50">50</option>
                            <option value="100">100</option>
                        </select>
                        <span id="lblROWCOUNT" class="mb-2 row1">Row count: 0</span>
                    </div>
                </div>
            </div>
        </section>

        <section class="section2">
            <div class="table-responsive">
                <table id="tblDOCUMENTS" class="table table-bordered table-striped">
                    <thead class="thead-dark">
                        <tr>
                            <th>Document Title</th>
                            <th>Document Date</th>
                            <th>Purpose</th>
                            <th>Categories</th>
                            <th>Departments</th>
                            <th>Tags</th>
                        </tr>
                    </thead>
                    <tbody id="tblBODY">
                    </tbody>
                </table>
            </div>

            <div id="pagination" class="text-center mt-4">
            </div>
        </section>
    </div>

    <!-- Loading Modal -->
    <div class="modal fade" id="divLOADING" tabindex="-1" role="dialog" aria-hidden="true">
        <div class="modal-dialog modal-dialog-centered" role="document">
            <div class="modal-content">
                <div class="modal-body text-center">
                    <span class="fa fa-spinner fa-spin fa-3x text-primary"></span>
                    <p class="mt-2">Searching...</p>
                </div>
            </div>
        </div>
    </div>

    <!-- Alert Modal -->
    <div class="modal fade" id="divALERT" tabindex="-1" role="dialog" aria-labelledby="alertTitle" aria-hidden="true">
        <div class="modal-dialog modal-dialog-centered" role="document">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title" id="alertTitle">System Message</h5>
                    <button type="button" class="close" data-dismiss="modal" aria-label="Close">
                        <span aria-hidden="true">&times;</span>
                    </button>
                </div>
                <div class="modal-body">
                    <span id="lblALERT"></span>
                </div>
                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" data-dismiss="modal">Close</button>
                </div>
            </div>
        </div>
    </div>

    <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.0/dist/umd/popper.min.js"></script>
    <script src="https://stackpath.bootstrapcdn.com/bootstrap/4.4.0/js/bootstrap.min.js"></script>

    <script type="text/javascript">
        $(document).ready(function() {
            // Search button click event
            $("#lnkSEARCH").click(function() {
                performSearch();
            });

            // Search on enter key in search text field
            $("#txtSEARCHTEXT").keypress(function(e) {
                if (e.which == 13) {
                    performSearch();
                }
            });
        });

        function performSearch(page = 1) {
            var search_text = $("#txtSEARCHTEXT").val().trim();
            var tags = $("#txtTAGS").val().trim().split(',').map(function(tag) {
                return tag.trim();
            }).filter(function(tag) {
                return tag.length > 0;
            });
            var categories = $("#txtCATEGORIES").val().trim().split(',').map(function(category) {
                return category.trim();
            }).filter(function(category) {
                return category.length > 0;
            });
            var departments = $("#txtDEPARTMENTS").val().trim().split(',').map(function(dept) {
                return dept.trim();
            }).filter(function(dept) {
                return dept.length > 0;
            });
            var date_from = $("#txtDATEFROM").val();
            var date_to = $("#txtDATETO").val();
            var page_size = $("#ddlPAGESIZE").val();

            // Show loading indicator
            $('#divLOADING').modal('show');

            // Build search parameters
            var searchParams = {
                search_text: search_text,
                tags: tags,
                categories: categories,
                departments: departments,
                date_from: date_from,
                date_to: date_to,
                page: page,
                page_size: parseInt(page_size),
                sort_by: 'date',
                sort_order: 'desc'
            };

            // Call the Python API
            $.ajax({
                url: "http://localhost:5000/search",
                method: "POST",
                dataType: "json",
                contentType: "application/json",
                data: JSON.stringify(searchParams),
                success: function(data) {
                    if (data.success) {
                        displayResults(data.results);
                        displayPagination(data.pagination);
                        $("#lblROWCOUNT").text("Row count: " + data.pagination.total_count);
                    } else {
                        $("#lblALERT").html("Error: " + (data.error || "Search failed"));
                        $("#divALERT").modal('show');
                        $("#tblBODY").html("<tr><td align='center' colspan='6'>No results</td></tr>");
                        $("#pagination").html("");
                    }

                    // Hide loading indicator
                    $('#divLOADING').modal('hide');
                },
                error: function(xhr, status, error) {
                    $("#lblALERT").html("Error connecting to API: " + error);
                    $("#divALERT").modal('show');
                    $("#tblBODY").html("<tr><td align='center' colspan='6'>No results</td></tr>");
                    $("#pagination").html("");
                    $('#divLOADING').modal('hide');
                }
            });
        }

        function displayResults(results) {
            var tbody = $("#tblBODY");
            tbody.empty();

            if (results.length === 0) {
                tbody.append("<tr><td align='center' colspan='6'>No records found</td></tr>");
                return;
            }

            $.each(results, function(index, doc) {
                var tr = $("<tr>");

                tr.append("<td>" + (doc.document_title || "N/A") + "</td>");
                tr.append("<td>" + (doc.document_date ? new Date(doc.document_date).toLocaleDateString() : "N/A") + "</td>");
                tr.append("<td>" + (doc.document_purpose || "N/A") + "</td>");
                tr.append("<td>" + (doc.categories && doc.categories.length > 0 ? doc.categories.join(', ') : "N/A") + "</td>");
                tr.append("<td>" + (doc.departments && doc.departments.length > 0 ? doc.departments.join(', ') : "N/A") + "</td>");
                tr.append("<td>" + (doc.tags && doc.tags.length > 0 ? doc.tags.join(', ') : "N/A") + "</td>");

                tbody.append(tr);
            });
        }

        function displayPagination(pagination) {
            var paginationDiv = $("#pagination");
            paginationDiv.empty();

            if (pagination.total_pages <= 1) {
                return;
            }

            var ul = $("<ul class='pagination justify-content-center'>");

            // Previous button
            var prevLi = $("<li class='page-item'>");
            var prevBtn = $("<a class='page-link' href='#' aria-label='Previous'>");
            prevBtn.html("<span aria-hidden='true'>&laquo;</span>");
            prevBtn.click(function(e) {
                e.preventDefault();
                performSearch(pagination.page - 1);
            });

            if (pagination.page <= 1) {
                prevLi.addClass("disabled");
            }

            prevLi.append(prevBtn);
            ul.append(prevLi);

            // Page numbers
            var startPage = Math.max(1, pagination.page - 2);
            var endPage = Math.min(pagination.total_pages, pagination.page + 2);

            if (startPage > 1) {
                var firstLi = $("<li class='page-item'>");
                var firstBtn = $("<a class='page-link' href='#'>1</a>");
                firstBtn.click(function(e) {
                    e.preventDefault();
                    performSearch(1);
                });
                firstLi.append(firstBtn);
                ul.append(firstLi);

                if (startPage > 2) {
                    ul.append("<li class='page-item disabled'><a class='page-link' href='#'>...</a></li>");
                }
            }

            for (var i = startPage; i <= endPage; i++) {
                var li = $("<li class='page-item'>");
                var btn = $("<a class='page-link' href='#'>" + i + "</a>");

                if (i === pagination.page) {
                    li.addClass("active");
                }

                btn.click(function(e) {
                    e.preventDefault();
                    performSearch(parseInt($(this).text()));
                });

                li.append(btn);
                ul.append(li);
            }

            if (endPage < pagination.total_pages) {
                if (endPage < pagination.total_pages - 1) {
                    ul.append("<li class='page-item disabled'><a class='page-link' href='#'>...</a></li>");
                }

                var lastLi = $("<li class='page-item'>");
                var lastBtn = $("<a class='page-link' href='#'>" + pagination.total_pages + "</a>");
                lastBtn.click(function(e) {
                    e.preventDefault();
                    performSearch(pagination.total_pages);
                });
                lastLi.append(lastBtn);
                ul.append(lastLi);
            }

            // Next button
            var nextLi = $("<li class='page-item'>");
            var nextBtn = $("<a class='page-link' href='#' aria-label='Next'>");
            nextBtn.html("<span aria-hidden='true'>&raquo;</span>");
            nextBtn.click(function(e) {
                e.preventDefault();
                performSearch(pagination.page + 1);
            });

            if (pagination.page >= pagination.total_pages) {
                nextLi.addClass("disabled");
            }

            nextLi.append(nextBtn);
            ul.append(nextLi);

            paginationDiv.append(ul);
        }
    </script>
</body>
</html>
