// Seeded discovery tool. The Python proof checkers do not call this program.
using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;

internal static class FindSquare
{
    private const int Side = 9;
    private static Random random;
    private static long[] entries;
    private static int[] weights;
    private static int target;
    private static readonly int[][] Rows = new int[Side][];

    private static bool IsPandigital(long n)
    {
        return String.Concat(n.ToString(CultureInfo.InvariantCulture).OrderBy(c => c)) == "0123456789";
    }

    private static bool PickRow(int[] available, out int[] picked)
    {
        // Choose seven, then complete them by finding a pair with the required sum.
        for (int attempt = 0; attempt < 12000; attempt++)
        {
            int need = target;
            for (int j = 0; j < 7; j++)
            {
                int k = random.Next(j, available.Length);
                int swap = available[k];
                available[k] = available[j];
                available[j] = swap;
                need -= weights[available[j]];
            }
            for (int j = 7; j < available.Length; j++)
            {
                for (int k = j + 1; k < available.Length; k++)
                {
                    if (weights[available[j]] + weights[available[k]] != need)
                        continue;
                    picked = new int[Side];
                    Array.Copy(available, picked, 7);
                    picked[7] = available[j];
                    picked[8] = available[k];
                    return true;
                }
            }
        }
        picked = null;
        return false;
    }

    private static bool LastRow(int[] remaining, int[] buffer, int begin, int count, int need)
    {
        if (count == Side)
            return need == 0;
        for (int j = begin; j <= remaining.Length - (Side - count); j++)
        {
            buffer[count] = remaining[j];
            if (LastRow(remaining, buffer, j + 1, count + 1, need - weights[remaining[j]]))
                return true;
        }
        return false;
    }

    private static bool MakeRows()
    {
        int[] remaining = Enumerable.Range(0, Side * Side).ToArray();
        for (int i = 0; i < 7; i++)
        {
            if (!PickRow(remaining, out Rows[i]))
                return false;
            remaining = remaining.Except(Rows[i]).ToArray();
        }
        // The two last rows have combined sum 2*target; one exact split suffices.
        int[] buffer = new int[Side];
        if (!LastRow(remaining, buffer, 0, 0, target))
            return false;
        Rows[7] = buffer;
        Rows[8] = remaining.Except(buffer).ToArray();
        return true;
    }

    // Each hexadecimal digit of a column code is one within-row index, 0..8.
    // Match the first four choices to the other five by their complementary sums.
    private static readonly Dictionary<int, List<int>> Prefixes = new Dictionary<int, List<int>>();
    private static readonly List<ulong> Columns = new List<ulong>();

    private static void ColumnPrefix(int i, int sum, int code)
    {
        if (i == 4)
        {
            List<int> bucket;
            if (!Prefixes.TryGetValue(sum, out bucket))
            {
                bucket = new List<int>();
                Prefixes.Add(sum, bucket);
            }
            bucket.Add(code);
            return;
        }
        for (int k = 0; k < Side; k++)
            ColumnPrefix(i + 1, sum + weights[Rows[i][k]], code | (k << (4 * i)));
    }

    private static void ColumnSuffix(int i, int sum, ulong code)
    {
        if (i == Side)
        {
            List<int> bucket;
            if (Prefixes.TryGetValue(target - sum, out bucket))
                foreach (int prefix in bucket)
                    Columns.Add(code | (uint)prefix);
            return;
        }
        for (int k = 0; k < Side; k++)
            ColumnSuffix(i + 1, sum + weights[Rows[i][k]], code | ((ulong)k << (4 * i)));
    }

    // Algorithm X. Each constraint is a cell, each choice is one admissible
    // column. Linked lists store active constraints and their remaining choices.
    private static int[] left, right, up, down, header, choiceId, size;
    private static readonly int[] Chosen = new int[Side];
    private static int searchNodes, coversTested;

    private static void MakeCoverTable()
    {
        const int headers = 1 + Side * Side;
        int length = headers + Side * Columns.Count;
        left = new int[length]; right = new int[length];
        up = new int[length]; down = new int[length];
        header = new int[length]; choiceId = new int[length];
        size = new int[headers];
        for (int i = 0; i < headers; i++)
        {
            left[i] = (i + headers - 1) % headers;
            right[i] = (i + 1) % headers;
            up[i] = down[i] = i;
        }
        int node = headers;
        for (int k = 0; k < Columns.Count; k++)
        {
            ulong code = Columns[k];
            int start = node;
            for (int i = 0; i < Side; i++, node++)
            {
                int cell = 1 + Side * i + (int)(code & 15);
                code >>= 4;
                header[node] = cell;
                choiceId[node] = k;
                left[node] = start + (i + Side - 1) % Side;
                right[node] = start + (i + 1) % Side;
                up[node] = up[cell];
                down[node] = cell;
                down[up[cell]] = node;
                up[cell] = node;
                size[cell]++;
            }
        }
    }

    private static void Cover(int cell)
    {
        right[left[cell]] = right[cell];
        left[right[cell]] = left[cell];
        for (int row = down[cell]; row != cell; row = down[row])
        {
            for (int j = right[row]; j != row; j = right[j])
            {
                down[up[j]] = down[j];
                up[down[j]] = up[j];
                size[header[j]]--;
            }
        }
    }

    private static void Uncover(int cell)
    {
        for (int row = up[cell]; row != cell; row = up[row])
        {
            for (int j = left[row]; j != row; j = left[j])
            {
                down[up[j]] = j;
                up[down[j]] = j;
                size[header[j]]++;
            }
        }
        right[left[cell]] = cell;
        left[right[cell]] = cell;
    }

    private static bool ExactCover(int depth)
    {
        // A fresh row partition is usually cheaper than exhausting a difficult one.
        if (++searchNodes > 30000 || coversTested > 100)
            return false;
        if (depth == Side)
        {
            coversTested++;
            return FindDiagonals();
        }
        int cell = right[0];
        for (int h = right[cell]; h != 0; h = right[h])
            if (size[h] < size[cell])
                cell = h;
        if (size[cell] == 0)
            return false;
        Cover(cell);
        for (int row = down[cell]; row != cell; row = down[row])
        {
            Chosen[depth] = choiceId[row];
            for (int j = right[row]; j != row; j = right[j])
                Cover(header[j]);
            if (ExactCover(depth + 1))
                return true;
            for (int j = left[row]; j != row; j = left[j])
                Uncover(header[j]);
            if (searchNodes > 30000 || coversTested > 100)
                break;
        }
        Uncover(cell);
        return false;
    }

    private static readonly int[,] Grid = new int[Side, Side];
    private static readonly List<int[]> Transversals = new List<int[]>();

    private static void EnumerateTransversals(int row, int used, int sum, int[] perm)
    {
        if (row == Side)
        {
            if (sum == target)
                Transversals.Add((int[])perm.Clone());
            return;
        }
        for (int c = 0; c < Side; c++)
        {
            if ((used & (1 << c)) != 0)
                continue;
            perm[row] = c;
            EnumerateTransversals(row + 1, used | (1 << c), sum + weights[Grid[row, c]], perm);
        }
    }

    private static bool FindDiagonals()
    {
        for (int j = 0; j < Side; j++)
        {
            ulong code = Columns[Chosen[j]];
            for (int i = 0; i < Side; i++)
            {
                Grid[i, j] = Rows[i][(int)(code & 15)];
                code >>= 4;
            }
        }
        Transversals.Clear();
        EnumerateTransversals(0, 0, 0, new int[Side]);
        int[] inverse = new int[Side], h = new int[Side], order = new int[Side];
        foreach (int[] p in Transversals)
        {
            for (int i = 0; i < Side; i++)
                inverse[p[i]] = i;
            foreach (int[] q in Transversals)
            {
                int fixedCount = 0;
                for (int i = 0; i < Side; i++)
                {
                    h[i] = inverse[q[i]];
                    if (h[i] == i)
                        fixedCount++;
                }
                if (fixedCount != 1)
                    continue;
                // The desired reversal has one fixed point and four 2-cycles.
                int pos = 0;
                bool valid = true;
                for (int i = 0; i < Side; i++)
                {
                    if (h[h[i]] != i)
                    {
                        valid = false;
                        break;
                    }
                    if (h[i] == i)
                        order[4] = i;
                    if (h[i] > i)
                    {
                        order[pos] = i;
                        order[8 - pos] = h[i];
                        pos++;
                    }
                }
                if (!valid)
                    continue;
                foreach (int row in order)
                    Console.WriteLine(String.Join(",", order.Select(j => entries[Grid[row, p[j]]]).ToArray()));
                return true;
            }
        }
        return false;
    }

    public static int Main(string[] args)
    {
        long first;
        int seed;
        if (args.Length != 2 || !long.TryParse(args[0], out first) ||
            !int.TryParse(args[1], out seed) || !IsPandigital(first))
        {
            Console.Error.WriteLine("Usage: FindSquare FIRST_PANDIGITAL SEED");
            return 1;
        }
        random = new Random(seed);
        var window = new List<long>();
        for (long n = first; window.Count < Side * Side && n <= 9876543210L; n += 9)
            if (IsPandigital(n))
                window.Add(n);
        long total = window.Sum();
        if (window.Count != Side * Side || total % Side != 0 || !IsPandigital(total / Side))
        {
            Console.Error.WriteLine("This window cannot supply a pandigital magic sum.");
            return 1;
        }
        entries = window.ToArray();
        weights = entries.Select(x => checked((int)((x - first) / 9))).ToArray();
        target = checked((int)((total / Side - Side * first) / 9));
        for (int trial = 1; trial <= 100000; trial++)
        {
            if (!MakeRows())
                continue;
            Prefixes.Clear();
            Columns.Clear();
            ColumnPrefix(0, 0, 0);
            ColumnSuffix(4, 0, 0);
            MakeCoverTable();
            searchNodes = coversTested = 0;
            if (ExactCover(0))
            {
                Console.Error.WriteLine("Found at trial {0}, magic constant {1}.", trial, total / Side);
                return 0;
            }
        }
        Console.Error.WriteLine("No witness found within the trial budget.");
        return 2;
    }
}
