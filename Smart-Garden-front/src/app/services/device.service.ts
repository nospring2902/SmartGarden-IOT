import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, of } from 'rxjs';
import { catchError, map } from 'rxjs/operators';

export type BinaryState = 0 | 1;

export interface DeviceStates {
  rain: BinaryState;
  valve: BinaryState;
}

@Injectable({
  providedIn: 'root'
})
export class DeviceService {
  private apiUrl = 'http://127.0.0.1:5000';

  constructor(private http: HttpClient) {}

  getStates(): Observable<DeviceStates | null> {
    return this.http.get(`${this.apiUrl}/deviceStates`, { responseType: 'json' }).pipe(
      map((response: any) => {
        if (!response || typeof response !== 'object') return null;
        const rain = (response.rain === 1 ? 1 : 0) as BinaryState;
        const valve = (response.valve === 1 ? 1 : 0) as BinaryState;
        return { rain, valve };
      }),
      catchError((err) => {
        console.error(err);
        return of(null);
      })
    );
  }

  setValve(valve: BinaryState): Observable<boolean> {
    return this.http.post(`${this.apiUrl}/setValve`, { valve }, { responseType: 'json' }).pipe(
      map(() => true),
      catchError((err) => {
        console.error(err);
        return of(false);
      })
    );
  }
}
