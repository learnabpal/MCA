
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

void insertion_sort(int arr[], int n)
{
	for (int i = 1; i < n; i++)
	{
		int key = arr[i];
		int j = i - 1;

		while (j >= 0 && arr[j] > key)
		{
			arr[j + 1] = arr[j];
			j--;
		}

		arr[j + 1] = key;
	}
}

void selection_sort(int arr[], int n)
{
	for (int i = 0; i < n - 1; i++)
	{
		int min = i;

		for (int j = i + 1; j < n; j++)
		{
			if (arr[j] < arr[min])
				min = j;
		}

		int temp = arr[i];
		arr[i] = arr[min];
		arr[min] = temp;
	}
}

int partition(int arr[], int low, int high)
{
	int pivot = arr[high];
	int i = low - 1;

	for (int j = low; j < high; j++)
	{
		if (arr[j] <= pivot)
		{
			i++;

			int temp = arr[i];
			arr[i] = arr[j];
			arr[j] = temp;
		}
	}

	int temp = arr[i + 1];
	arr[i + 1] = arr[high];
	arr[high] = temp;

	return i + 1;
}

void quick_sort(int arr[], int low, int high)
{
	if (low < high)
	{
		int p = partition(arr, low, high);

		quick_sort(arr, low, p - 1);
		quick_sort(arr, p + 1, high);
	}
}

void merge(int arr[], int low, int mid, int high)
{
	int n1 = mid - low + 1;
	int n2 = high - mid;

	int *left = new int[n1];
	int *right = new int[n2];

	for (int i = 0; i < n1; i++)
		left[i] = arr[low + i];

	for (int i = 0; i < n2; i++)
		right[i] = arr[mid + 1 + i];

	int i = 0, j = 0, k = low;

	while (i < n1 && j < n2)
	{
		if (left[i] <= right[j])
			arr[k++] = left[i++];
		else
			arr[k++] = right[j++];
	}

	while (i < n1)
		arr[k++] = left[i++];

	while (j < n2)
		arr[k++] = right[j++];

	delete[] left;
	delete[] right;
}

void merge_sort(int arr[], int low, int high)
{
	if (low < high)
	{
		int mid = low + (high - low) / 2;

		merge_sort(arr, low, mid);
		merge_sort(arr, mid + 1, high);

		merge(arr, low, mid, high);
	}
}

void heapify(int arr[], int n, int i)
{
	int largest = i;
	int l = 2 * i + 1;
	int r = 2 * i + 2;

	if (l < n && arr[l] > arr[largest])
		largest = l;

	if (r < n && arr[r] > arr[largest])
		largest = r;

	if (largest != i)
	{
		int temp = arr[i];
		arr[i] = arr[largest];
		arr[largest] = temp;

		heapify(arr, n, largest);
	}
}

void heap_sort(int arr[], int n)
{
	for (int i = n / 2 - 1; i >= 0; i--)
		heapify(arr, n, i);

	for (int i = n - 1; i > 0; i--)
	{
		int temp = arr[0];
		arr[0] = arr[i];
		arr[i] = temp;

		heapify(arr, i, 0);
	}
}

void print_array(int arr[], int n)
{
	for (int i = 0; i < n; i++)
		cout << arr[i] << " ";

	cout << endl;
}

int main()
{
	int n, choice;

	cout << "Enter number of elements: ";
	cin >> n;

	int array[n];

	cout << "Enter array elements: ";
	for (int i = 0; i < n; i++)
		cin >> array[i];

	do
	{
		cout << "\n1. Bubble Sort";
		cout << "\n2. Insertion Sort";
		cout << "\n3. Selection Sort";
		cout << "\n4. Quick Sort";
		cout << "\n5. Merge Sort";
		cout << "\n6. Heap Sort";
		cout << "\n7. Exit";
		cout << "\nEnter choice: ";
		cin >> choice;

		int arr[n];
		for (int i = 0; i < n; i++)
			arr[i] = array[i];

		switch (choice)
		{
		case 1:
			bubble_sort(arr, n);
			break;

		case 2:
			insertion_sort(arr, n);
			break;

		case 3:
			selection_sort(arr, n);
			break;

		case 4:
			quick_sort(arr, 0, n - 1);
			break;

		case 5:
			merge_sort(arr, 0, n - 1);
			break;

		case 6:
			heap_sort(arr, n);
			break;

		case 7:
			break;

		default:
			cout << "Invalid choice\n";
			continue;
		}

		if (choice >= 1 && choice <= 6)
		{
			cout << "Sorted array: ";
			print_array(arr, n);
		}

	} while (choice != 7);

	return 0;
}
