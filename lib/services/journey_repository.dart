import 'package:dio/dio.dart';
import 'package:bluebus/generated_client/export.dart' as backend;
import '../constants.dart';
import '../models/journey.dart';

class JourneyRepository {
  static Future<List<Journey>> planJourney({
    required double originLat,
    required double originLon,
    required double destLat,
    required double destLon,
  }) async {
    return await _withStatusCodeExceptions(() async {
      final response = await backendClient.getMbusApiV3PlanJourney(
        originLat: originLat,
        originLon: originLon,
        destLat: destLat,
        destLon: destLon,
      );
      return response.journeys.map(Journey.fromBackend).toList();
    }, "plan journey");
  }

  static Future<backend.PlanWalkingResponse> planWalking({
    required double originLat,
    required double originLon,
    required double destLat,
    required double destLon,
  }) async {
    return await _withStatusCodeExceptions(
      () => backendClient.getApiV4PlanWalking(
        originLat: originLat,
        originLon: originLon,
        destLat: destLat,
        destLon: destLon,
      ),
      "plan walking",
    );
  }

  static Future<T> _withStatusCodeExceptions<T>(
    Future<T> Function() inner,
    String action,
  ) async {
    try {
      return await inner();
    } on DioException catch (e) {
      final res = e.response;
      if (res != null && res.statusCode != 200) {
        throw Exception('Failed to $action: status ${res.statusCode}');
      }
      rethrow;
    } catch (e) {
      rethrow;
    }
  }
}
