import java.util.*;

public class Sort {
      static int[] bubble(int[] arr) {
            int n = arr.length;
            int count = 0;
            for (int i = 0; i < n - 1; i++) {
                  for (int j = 0; j < n - i - 1; j++) {
                        count++;
                        if (arr[j] > arr[j + 1]) {
                              int temp = arr[j];
                              arr[j] = arr[j + 1];
                              arr[j + 1] = temp;
                        }
                  }
            }
            System.out.println(count);
            return arr;
      }

      static int[] insertion(int[] arr){
            return arr; 
      }

      static int[] selection(int[] arr) {
            
		return arr;
      }

      static int[] merge(int[] arr){
            return arr;
      }

      public static void main(String[] args) {
            System.out.println(Arrays.toString(Sort.bubble(new int[] { 9, 1, 8, 5, 4, 7, 6, 3, 2 })));
            System.out.println(Arrays.toString(Sort.bubble(new int[] { 1, 2, 3, 4, 5, 6, 7, 8, 9 })));
      }
}
