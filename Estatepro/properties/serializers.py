from .models import create_property
from rest_framework import serializers


class PropertiesSerializer(serializers.ModelSerializer):

    class Meta:
        model = create_property
        fields = '__all__'
        search = ('price','created_at')

        #extra_kwargs ={
            # 'area':{
            #     'required': True,
            #     'allow_blank':False,
            #     'allow_null': False
            # },
        #     'status':{
        #         'required': True,
        #         'allow_blank':False,
        #         'allow_null': False
        #     },
        #     'bedroom':{
        #         'required': True,
        #         'allow_blank':False,
        #         'allow_null': False
        #     },
        #     'bathroom':{
        #         'required': True,
        #         'allow_blank':False,
        #         'allow_null': False
        #     }
        # }

