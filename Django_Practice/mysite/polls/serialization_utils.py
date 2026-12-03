from django.core import serializers

def serialize_data(queryset, output_format="json", fields=None):
    return serializers.serialize(
        output_format,
        queryset,
        fields=fields
    )


def deserialize_data(data, input_format="json"):
    return serializers.deserialize(
        input_format,
        data
    )
