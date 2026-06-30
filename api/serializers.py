from rest_framework import serializers
from .models import CarBrand, Car,Comment



# class CarSeralizerForCarBrand(serializers.ModelSerializer):
#     class Meta:
#         model = Car
#         exclude = ['brand']



class CarSerializerForCarBrand(serializers.ModelSerializer):
    class Meta:
        model = Car
        exclude = ['brand']

class CarBrandSerializerForDetail(serializers.ModelSerializer):
    cars = CarSerializerForCarBrand(many=True, read_only=True, source='car_set')
    class Meta:
        model = CarBrand
        fields = '__all__'

class CarBrandSerializer(serializers.ModelSerializer):

    # cars = serializers.StringRelatedField(many=True, source='car_set')
    # cars = serializers.PrimaryKeyRelatedField(many=True, read_only=True, source='car_set')
    # cars = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='car-detail', source='car_set')
    # cars = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name', source='car_set')

    # url = serializers.HyperlinkedIdentityField(view_name='carbrand-detail')

    cars = CarSerializerForCarBrand(many=True, read_only=True, source='car_set')

    class Meta:
        model = CarBrand
        fields = ['id', 'name', 'country', 'cars']


class CarBrandSerialiserForCar(serializers.ModelSerializer):
    class Meta:
        model = CarBrand
        fields = '__all__'


class CarSerializer(serializers.ModelSerializer):

    brand_name = serializers.CharField(source = "brand.name")

    carbrand = CarBrandSerialiserForCar(read_only = True)

    my_carbrand = serializers.ChoiceField(choices=CarBrand.objects.all(), write_only = True)

    class Meta:
        model = Car
        fields = '__all__'
        depth = 1

    def create(self, validated_data):
        brand = validated_data.pop("my_carbrand")
        car = Car.objects.create(**validated_data, brand=brand)
        return car
    
    def update(self, instance, validated_data):
        if "my_carbrand" in validated_data:
            instance.brand = validated_data.pop("my_carbrand")

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()
        return instance
        

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id','text']
        