#include <iostream>
#include <string>

using namespace std;

const int MAX = 100;
const string OF = "Deque overflow", UF = "Deque underflow";

class Deque
{
      char arr[MAX];
      int f, r;

      bool is_empty()
      {
            return f == -1;
      }

      bool is_full()
      {
            return f == (r + 1) % MAX;
      }

      void reset() { f = r = -1; }
      void init() { f = r = 0; }

      int incr(int x) { return (x + 1) % MAX; }
      int decr(int x) { return (x - 1 + MAX) % MAX; }

public:
      Deque()
      {
            reset();
      }

      void insert_front(char x)
      {
            if (is_full())
            {
                  cout << OF << endl;
                  return;
            }

            if (is_empty())
            {
                  init();
            }
            else
            {
                  f = decr(f);
            }

            arr[f] = x;
      }

      void insert_rear(char x)
      {
            if (is_full())
            {
                  cout << OF << endl;
                  return;
            }

            if (is_empty())
            {
                  init();
            }
            else
            {
                  r = incr(r);
            }

            arr[r] = x;
      }

      char delete_front()
      {
            if (is_empty())
            {
                  cout << UF << endl;
                  return '\0';
            }
            char v = arr[f];
            if (f == r)
            {
                  reset();
            }
            else
            {
                  f = incr(f);
            }
            return v;
      }

      char delete_rear()
      {
            if (is_empty())
            {
                  cout << UF << endl;
                  return '\0';
            }
            char v = arr[r];
            if (f == r)
            {
                  reset();
            }
            else
            {
                  r = decr(r);
            }
            return v;
      }

      char front()
      {
            if (is_empty())
            {
                  cout << UF << endl;
                  return '\0';
            }
            return arr[f];
      }

      char rear()
      {
            if (is_empty())
            {
                  cout << UF << endl;
                  return '\0';
            }
            return arr[r];
      }

      int size() { return is_empty() ? 0 : (r - f + MAX) % MAX + 1; }

      void display()
      {
            if (is_empty())
            {
                  cout << "Deque is empty" << endl;
                  return;
            }
            cout << "Deque: ";
            int i = f;
            while (true)
            {
                  cout << arr[i] << " ";
                  if (i == r)
                        break;
                  i = (i + 1) % MAX;
            }
            cout << endl;
      }
};

void do_deque()
{
      Deque dq = Deque();
      char x;
      for (int i = 1; i <= 2; i++)
      {
            cout << "Insert at front: ";
            cin >> x;
            dq.insert_front(x);
            cout << "Insert at rear: ";
            cin >> x;
            dq.insert_rear(x);
      }

      dq.display();

      dq.delete_front();
      dq.delete_rear();

      dq.display();

      cout << "Front: " << dq.front() << endl;
      cout << "Rear: " << dq.rear() << endl;
      cout << "Count: " << dq.size() << endl;
}

void check_palindrome()
{
      Deque dq = Deque();
      string s;
      cout << "Enter a string: ";
      cin.ignore();
      getline(cin, s);
      for (int i = 0; i < s.length(); i++)
      {
            dq.insert_rear(s[i]);
      }
      bool is_pd = true;
      while (dq.size() > 1)
      {
            if (dq.delete_front() != dq.delete_rear())
            {
                  is_pd = false;
                  break;
            }
      }
      if (is_pd)
            cout << "Palindrome string" << endl;
      else
            cout << "Not a palindrome string" << endl;
}

int main()
{
      do_deque();
      check_palindrome();
      return 0;
}