#include <iostream>
using namespace std;

void bubble_sort(int arr[], int n)
{
	for (int i = 0; i < n - 1; i++)
	{
		for (int j = 0; j < n - i - 1; j++)
		{
			if (arr[j] > arr[j + 1])
			{
				int temp = arr[j];
				arr[j] = arr[j + 1];
				arr[j + 1] = temp;
			}
		}
	}
}

void insertion_sort(int arr[],int n){
	
}

void selection_sort(int arr[],int n){

}void print_array(int arr[],int n){
	for(int i = 0 ; i<n ; i++){
		cout<<arr[i]<< " ";
	}
	cout << endl;
}



int main()
{

	return 0;
}