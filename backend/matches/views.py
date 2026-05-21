from rest_framework.response import Response
from rest_framework.decorators import api_view
from core.mongo import db

@api_view(['GET'])
def get_matches(request):

    matches = list(db.matches.find({}, {"_id": 0}))

    return Response(matches)