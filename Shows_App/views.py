from django.shortcuts import render
from django.db import connection

def home(request):
    return render(request, 'Shows_App/home.html')

def dictfetchall(cursor):

    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]

def query_results(request):
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT S.VID, MIN(S.TicketsSold) AS Min_Tickets
            FROM (
                SELECT A.aName, MAX(A.ContractYears) AS MaxContract
                FROM Artists A
                WHERE A.aName LIKE 'C%'
                GROUP BY A.mID
            ) AS MaxArtist
            JOIN Shows S ON MaxArtist.aName = S.aName
            GROUP BY S.VID
            ORDER BY Min_Tickets DESC
        """)
        results1 = dictfetchall(cursor)

    x = request.GET.get('x')
    y = request.GET.get('y')
    results2 = []

    if x and y:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT V.VID, COUNT(*) AS NotSameManagerCount
                FROM Shows S
                JOIN Tickets T ON S.SID = T.SID
                JOIN Venues V ON S.VID = V.VID
                JOIN Artists A ON S.AName = A.AName
                WHERE T.Quantity >= %s
                  AND S.MName <> A.MName
                GROUP BY V.VID
                HAVING COUNT(*) >= %s
                ORDER BY V.VID ASC
            """, [y, x])
            results2 = dictfetchall(cursor)

    return render(request, 'Shows_App/query_results.html', {
        'results1': results1,
        'results2': results2
    })

def add_show(request):
    return render(request, 'Shows_App/Add_a_new_show.html')
